# synth_from_many.py
# Combina vários arquivos de tracking (Date, Time, Latitude, Longitude),
# ajusta um CRW único (Lognormal para passos +   para ângulos)
# e gera UMA trajetória sintética para um período e número de pontos desejados.

import os
import numpy as np
import pandas as pd
import matplotlib.pyplot as plt

# ---------------- utilidades geométricas e circulares ----------------

def deg_to_m(lat_deg: float):
    lat_rad = np.deg2rad(lat_deg)
    m_per_deg_lat = 111320.0
    m_per_deg_lon = 111320.0 * np.cos(lat_rad)
    return m_per_deg_lat, m_per_deg_lon

def meters_to_deg(dy_m: float, dx_m: float, lat_ref_deg: float):
    m_per_deg_lat, m_per_deg_lon = deg_to_m(lat_ref_deg)
    dlat = dy_m / m_per_deg_lat
    dlon = dx_m / m_per_deg_lon
    return dlat, dlon

def compute_steps_and_angles(lat: np.ndarray, lon: np.ndarray):
    lat_ref = float(np.nanmean(lat))
    m_per_deg_lat, m_per_deg_lon = deg_to_m(lat_ref)
    dy = np.diff(lat) * m_per_deg_lat
    dx = np.diff(lon) * m_per_deg_lon
    steps = np.hypot(dx, dy)
    bearings = np.arctan2(dy, dx)
    dtheta = np.diff(bearings)
    dtheta = (dtheta + np.pi) % (2*np.pi) - np.pi
    return steps, bearings, dtheta

def fit_lognormal(steps: np.ndarray):
    s = steps[np.isfinite(steps) & (steps > 0)]
    if len(s) < 5:
        mu, sigma = np.log(np.nanmean(s) if len(s) else 1.0), 0.5
    else:
        logs = np.log(s)
        mu = float(np.nanmean(logs))
        sigma = float(np.nanstd(logs, ddof=1))
        sigma = max(sigma, 1e-3)
    return mu, sigma

def circ_mean(angles: np.ndarray):
    S = float(np.nanmean(np.sin(angles)))
    C = float(np.nanmean(np.cos(angles)))
    return float(np.arctan2(S, C))

def circ_R(angles: np.ndarray):
    S = float(np.nanmean(np.sin(angles)))
    C = float(np.nanmean(np.cos(angles)))
    return float(np.hypot(S, C))

def estimate_kappa(R: float):
    # aproximações padrão para kappa da von Mises
    if R < 0.53:
        return 2*R + R**3 + (5*R**5)/6
    elif R < 0.85:
        return -0.4 + 1.39*R + 0.43/(1-R)
    else:
        return 1/(R**3 - 4*R**2 + 3*R)

# ---------------- IO, pooling e simulação ----------------

def load_track_known_schema(path: str) -> pd.DataFrame:
    """Lê arquivo com colunas Modelo,Modulo,Dado,Data,Hora,Latitude,Longitude,Temperatura -> timestamp, lat, lon."""
    df = pd.read_csv(path)
    df.columns = [c.strip() for c in df.columns]
    req = ['Data', 'Hora', 'Latitude', 'Longitude']
    if not all(c in df.columns for c in req):
        raise ValueError(f"{os.path.basename(path)} não tem colunas {req}. Tem: {df.columns.tolist()}")
    
    # Filtrar dados inválidos
    df = df[~df['Data'].astype(str).str.contains('ff|FF', na=False)]
    df = df[~df['Hora'].astype(str).str.contains('ff|FF', na=False)]
    df = df[(df['Latitude'] != 0.0) & (df['Longitude'] != 0.0)]
    df = df[df['Latitude'].notna() & df['Longitude'].notna()]
    
    # Converter Data e Hora para timestamp
    # Formato esperado: DD/MM/AA HH:MM:SS
    try:
        ts = pd.to_datetime(df['Data'].astype(str) + ' ' + df['Hora'].astype(str), 
                           format='%d/%m/%y %H:%M:%S', errors='coerce')
    except:
        # Tentar formato alternativo se necessário
        ts = pd.to_datetime(df['Data'].astype(str) + ' ' + df['Hora'].astype(str), errors='coerce')
    
    out = pd.DataFrame({
        'timestamp': ts,
        'lat': pd.to_numeric(df['Latitude'], errors='coerce'),
        'lon': pd.to_numeric(df['Longitude'], errors='coerce'),
        'source': os.path.basename(path)
    }).dropna().sort_values('timestamp').reset_index(drop=True)
    
    return out

def pool_data(paths: list[str], start: str, end: str) -> pd.DataFrame:
    """Carrega e concatena dados de vários arquivos, filtrando pelo período."""
    t0, t1 = pd.to_datetime(start), pd.to_datetime(end)
    dfs = []
    for p in paths:
        if not os.path.exists(p):
            print(f"[aviso] arquivo não encontrado: {p}")
            continue
        df = load_track_known_schema(p)
        df = df[(df['timestamp'] >= t0) & (df['timestamp'] <= t1)]
        if len(df) > 0:
            dfs.append(df)
    if not dfs:
        raise ValueError("Nenhum dado encontrado no período informado nos paths fornecidos.")
    data = pd.concat(dfs, ignore_index=True).sort_values('timestamp')
    return data.reset_index(drop=True)

def choose_start_location(pooled: pd.DataFrame, strategy: str = "centroid_first_points") -> tuple[float, float]:
    """
    Estratégias para posição inicial:
      - 'centroid_first_points': média das primeiras posições de cada fonte no período.
      - 'first_point': usa o primeiro ponto do conjunto poolado.
    """
    if strategy == "first_point":
        row = pooled.iloc[0]
        return float(row['lat']), float(row['lon'])
    # centroid_first_points
    firsts = pooled.sort_values('timestamp').groupby('source').head(1)
    return float(firsts['lat'].mean()), float(firsts['lon'].mean())

def simulate_crw_with_timestamps(lat0, lon0, timestamps: pd.DatetimeIndex,
                                 mu_log, sigma_log, mean_turn, kappa,
                                 initial_bearing, seed: int = 42) -> pd.DataFrame:
    """Simula CRW recebendo a série de timestamps já pronta (tamanho N)."""
    rng = np.random.default_rng(seed)
    N = len(timestamps)
    if N < 2:
        raise ValueError("É preciso pelo menos 2 timestamps para simular.")
    lat = np.empty(N, dtype=float)
    lon = np.empty(N, dtype=float)
    lat[0], lon[0] = float(lat0), float(lon0)

    bearing = float(initial_bearing)
    lat_ref = float(lat0)

    for i in range(N-1):
        step = float(rng.lognormal(mean=mu_log, sigma=sigma_log))
        turn = float(rng.vonmises(mu=mean_turn, kappa=max(kappa, 1e-6)))
        bearing = (bearing + turn + np.pi) % (2*np.pi) - np.pi
        dx = step * np.cos(bearing)
        dy = step * np.sin(bearing)
        dlat, dlon = meters_to_deg(dy, dx, lat_ref)
        lat[i+1] = lat[i] + dlat
        lon[i+1] = lon[i] + dlon

    return pd.DataFrame({'timestamp': pd.to_datetime(timestamps), 'lat': lat, 'lon': lon})

def plot_pool_vs_synth(pool_df: pd.DataFrame, synth_df: pd.DataFrame,
                       title: str, save_path: str | None = None, show: bool = True):
    plt.figure()
    # trilhas reais (todas as fontes)
    for src, g in pool_df.groupby('source'):
        plt.plot(g['lon'].values, g['lat'].values, linewidth=0.8, alpha=0.7, label=f"real - {src}")
    # trajetória sintética
    plt.plot(synth_df['lon'].values, synth_df['lat'].values, linewidth=1.5, linestyle='--', label='sintético')
    plt.title(title)
    plt.xlabel("Longitude")
    plt.ylabel("Latitude")
    plt.legend(loc="best", fontsize=8)
    plt.tight_layout()
    if save_path:
        os.makedirs(os.path.dirname(save_path), exist_ok=True)
        plt.savefig(save_path, dpi=150)
    if show:
        plt.show()
    else:
        plt.close()

# ---------------- função principal ----------------

def generate_pooled_csv(paths: list[str],
                        start: str,
                        end: str,
                        n_points: int,
                        out_csv: str = "saida/pooled_sintetico.csv",
                        plot_png: str | None = "saida/pooled_real_vs_sintetico.png",
                        start_loc_strategy: str = "centroid_first_points",
                        seed: int = 2025):
    """
    paths  : lista de caminhos de arquivos (múltiplos inputs)
    start  : início do período (ex: '2016-05-15 12:00:00')
    end    : fim do período   (ex: '2016-05-16 00:00:00')
    n_points: número de pontos no CSV final (>= 2)
    out_csv : caminho do CSV final (um único arquivo)
    plot_png: caminho do gráfico comparando o pool real vs. sintético (passe None para não salvar)
    start_loc_strategy: 'centroid_first_points' ou 'first_point'
    seed   : semente para reprodutibilidade
    """
    if n_points < 2:
        raise ValueError("n_points precisa ser >= 2.")

    # 1) carrega e filtra todos os dados no período
    pooled = pool_data(paths, start, end)
    if len(pooled) < 5:
        raise ValueError(f"Poucos dados no período ({len(pooled)} pontos) somando todos os arquivos.")

    # 2) ajusta CRW nos dados combinados
    steps_all, bearings_all, dtheta_all = compute_steps_and_angles(pooled['lat'].values, pooled['lon'].values)
    if len(steps_all) < 3 or len(dtheta_all) < 2:
        raise ValueError("Período não possui dinâmica suficiente para ajustar o modelo (pool combinado).")
    mu_log, sigma_log = fit_lognormal(steps_all)
    mean_turn = circ_mean(dtheta_all)
    R = circ_R(dtheta_all)
    kappa = estimate_kappa(R) if np.isfinite(R) and R > 1e-6 else 1e-3

    # 3) define posição inicial e bearing inicial
    lat0, lon0 = choose_start_location(pooled, strategy=start_loc_strategy)
    # bearing inicial: entre os dois primeiros pontos do conjunto ordenado
    pooled_sorted = pooled.sort_values('timestamp').reset_index(drop=True)
    lat_a, lon_a = pooled_sorted['lat'].iloc[0], pooled_sorted['lon'].iloc[0]
    lat_b, lon_b = pooled_sorted['lat'].iloc[1], pooled_sorted['lon'].iloc[1]
    m_per_deg_lat, m_per_deg_lon = deg_to_m(lat_a)
    init_bearing = float(np.arctan2((lat_b - lat_a) * m_per_deg_lat,
                                    (lon_b - lon_a) * m_per_deg_lon))

    # 4) constrói timestamps uniformemente espaçados entre start e end
    t0, t1 = pd.to_datetime(start), pd.to_datetime(end)
    timestamps = pd.date_range(start=t0, end=t1, periods=n_points)

    # 5) simula
    synth = simulate_crw_with_timestamps(
        lat0=lat0, lon0=lon0, timestamps=timestamps,
        mu_log=mu_log, sigma_log=sigma_log,
        mean_turn=mean_turn, kappa=kappa,
        initial_bearing=init_bearing, seed=seed
    )

    # 6) salva saída e gráfico
    os.makedirs(os.path.dirname(out_csv) or ".", exist_ok=True)
    synth.to_csv(out_csv, index=False)

    if plot_png is not None:
        plot_pool_vs_synth(pooled, synth,
                           f"Pool {os.path.basename(paths[0])} + {len(paths)-1} outros [{t0} → {t1}]",
                           save_path=plot_png, show=True)

    return synth

if __name__ == "__main__":
    paths = [
        "/home/rosales/Repos/2025-2A-T08-EC11-G02/data/Capuchin monkey/F01_001_abril_a_julho_2021.TXT",
        "/home/rosales/Repos/2025-2A-T08-EC11-G02/data/Capuchin monkey/F01_002_julho_a_setembro_2021.TXT",
        "/home/rosales/Repos/2025-2A-T08-EC11-G02/data/Capuchin monkey/F01_003_dezembro_2021_a_marco_2022.txt",
        "/home/rosales/Repos/2025-2A-T08-EC11-G02/data/Capuchin monkey/F01_005_fevereiro_a_marco_2023.txt",
        "/home/rosales/Repos/2025-2A-T08-EC11-G02/data/Capuchin monkey/F01_006_marco_2023.txt",
        "/home/rosales/Repos/2025-2A-T08-EC11-G02/data/Capuchin monkey/F01_007_marco_a_abril_2023.txt",
        "/home/rosales/Repos/2025-2A-T08-EC11-G02/data/Capuchin monkey/F02.TXT",
        "/home/rosales/Repos/2025-2A-T08-EC11-G02/data/Capuchin monkey/F03.txt",
        "/home/rosales/Repos/2025-2A-T08-EC11-G02/data/Capuchin monkey/F07.txt",
        "/home/rosales/Repos/2025-2A-T08-EC11-G02/data/Capuchin monkey/F08.txt"
    ]
    start = "2021-04-22 12:00:00"  # Updated to match actual data from April 2021
    end   = "2021-05-15 23:59:59"  # Updated to use data from May 2021
    n_points = 2500

    out_csv  = "output_monkey/pooled_sintetico.csv"
    plot_png = "output_monkey/pooled_real_vs_sintetico.png"

    generate_pooled_csv(paths, start, end, n_points,
                        out_csv=out_csv,
                        plot_png=plot_png,
                        start_loc_strategy="centroid_first_points",
                        seed=123)
    print(f"CSV gerado em: {out_csv}")
    print(f"Gráfico salvo em: {plot_png}")
