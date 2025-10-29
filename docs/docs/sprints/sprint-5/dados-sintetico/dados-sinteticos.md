---
id: crw-generator
title: Gerador de Dados Sintéticos (CRW)
sidebar_position: 1
---

# Gerador de Dados Sintéticos

Este módulo implementa um **gerador de trajetórias sintéticas** baseado no modelo matemático **Correlated Random Walk (CRW)** — uma formulação estatística que combina **análise vetorial, estatística circular e distribuições probabilísticas** para reproduzir padrões de movimento realistas.

Ele foi desenvolvido para gerar **dados artificiais de movimento** a partir de rastreamentos reais de animais monitorados (ex.: *macacos-prego* e *jaguatiricas*), preservando a estrutura estatística das trajetórias originais e permitindo comparações visuais com as trilhas reais.


## 1. Introdução ao Modelo CRW

O **CRW (Correlated Random Walk)** é um modelo probabilístico de movimento no qual **a direção de cada passo depende parcialmente da direção anterior**. Isso permite representar **movimentos suaves e realistas**, com persistência direcional semelhante à observada em trajetórias reais.

Cada deslocamento é definido por:
- Um **comprimento de passo** `s` (distância percorrida) — modelado por uma **distribuição Lognormal**.
- Um **ângulo de giro** `Δθ` — modelado por uma **distribuição von Mises**, equivalente circular da Normal.

---

## 2. Estrutura Computacional

```mermaid
flowchart TD
    A[Arquivos de rastreamento GPS] --> B[Leitura e limpeza dos dados]
    B --> C[Conversão para metros e cálculo de passos/ângulos]
    C --> D[Ajuste de distribuições Lognormal e von Mises]
    D --> E[Simulação CRW com parâmetros estimados]
    E --> F[Exportação de CSV e gráfico comparativo]
```

## 3. Fundamentos Matemáticos

### Conversão Espacial

As coordenadas geográficas são convertidas para deslocamentos métricos usando aproximações locais:

```
metros_por_grau_lat = 111,320
metros_por_grau_lon = 111,320 × cos(latitude_média)

Δy = (lat_{i+1} − lat_i) × metros_por_grau_lat
Δx = (lon_{i+1} − lon_i) × metros_por_grau_lon
```

> Observação: `latitude_média` é a média das latitudes do conjunto usado para conversão.

### Cálculo de Passos e Giros

**Distância percorrida (passo):**
```
s = sqrt(Δx^2 + Δy^2)
```

**Direção (bearing):**
```
theta = atan2(Δy, Δx)
```

**Giro angular entre passos consecutivos (normalizado para [-π, π]):**
```
Δtheta = (theta_next − theta + π) mod (2π) − π
```


### Ajuste de Distribuições

**Passos (Lognormal):**
```
s ~ Lognormal(μ, σ)
μ = mean( ln(s) )
σ = std ( ln(s) )
```

**Giros (von Mises):**
```
S = mean( sin(Δtheta) )
C = mean( cos(Δtheta) )
mu_turn = atan2(S, C)     # média circular dos giros
R = sqrt( S^2 + C^2 )     # comprimento da resultante (0 a 1)
```

**Estimativa de kappa (concentração direcional) a partir de R:**
```
se R < 0.53:
  kappa ≈ 2R + R^3 + (5R^5)/6
elif R < 0.85:
  kappa ≈ -0.4 + 1.39R + 0.43/(1 - R)
else:
  kappa ≈ 1 / (R^3 - 4R^2 + 3R)
```

---

### Simulação CRW

Para cada passo `i`:

```
s_i       ~ Lognormal(μ, σ)
Δtheta_i  ~ von Mises(mu_turn, kappa)

bearing_{i+1} = (bearing_i + Δtheta_i + π) mod (2π) − π
dx_i = s_i × cos(bearing_i)
dy_i = s_i × sin(bearing_i)

Δlat_i = dy_i / metros_por_grau_lat
Δlon_i = dx_i / metros_por_grau_lon

lat_{i+1} = lat_i + Δlat_i
lon_{i+1} = lon_i + Δlon_i
```

Os `timestamps` são definidos de forma **uniforme** entre `start` e `end`, com total de `n_points`.


## 4. Configuração de rodagem


Existe alguns parametros que podem ser configurados par aa geração dos dados.

### Parâmetros

- **`paths`** (list): Lista de caminhos para os arquivos de dados originais (.TXT) contendo informações dos macacos-prego
- **`start`** (str): Data e hora de início do período para geração dos dados sintéticos no formato "YYYY-MM-DD HH:MM:SS"
- **`end`** (str): Data e hora de fim do período para geração dos dados sintéticos no formato "YYYY-MM-DD HH:MM:SS"
- **`n_points`** (int): Número de pontos de dados sintéticos a serem gerados no período especificado
- **`out_csv`** (str): Caminho e nome do arquivo CSV de saída onde serão salvos os dados sintéticos gerados
- **`plot_png`** (str): Caminho e nome do arquivo PNG onde será salvo o gráfico comparativo entre dados reais e sintéticos


```python
# Exemplo de uso (dentro do notebook)
from generator_monkey import generate_pooled_csv

generate_pooled_csv(
    paths=[
        "/home/rosales/Repos/2025-2A-T08-EC11-G02/data/Capuchin monkey/F01_001_abril_a_julho_2021.TXT",
        "/home/rosales/Repos/2025-2A-T08-EC11-G02/data/Capuchin monkey/F02.TXT"
    ],
    start="2021-04-22 12:00:00",
    end="2021-05-15 23:59:59",
    n_points=2500,
    out_csv="output_monkey/pooled_sintetico.csv",
    plot_png="output_monkey/pooled_real_vs_sintetico.png"
)
```

## 5. Como Rodar

### Scripts disponíveis

| Espécie / Contexto                     | Caminho                                                                                 | Descrição                                                              |
| -------------------------------------- | --------------------------------------------------------------------------------------- | ---------------------------------------------------------------------- |
| 🐒 **Macacos-prego (Capuchin Monkey)** | `/home/rosales/Repos/2025-2A-T08-EC11-G02/notebooks/syntethic_data/generator_monkey.py` | Gera trajetória sintética combinando rastros de *Sapajus libidinosus*. |
| 🐆 **Jaguatirica (Ocelot)**            | `/home/rosales/Repos/2025-2A-T08-EC11-G02/notebooks/syntethic_data/generator_ocelot.py` | Gera trajetória sintética para dados de *Leopardus pardalis*.          |
| 🗺 **Visualização e análise**          | `/home/rosales/Repos/2025-2A-T08-EC11-G02/notebooks/syntethic_data/map_plotting.ipynb`  | Plota mapas comparativos e avalia sobreposição real × sintético.       |

### 🚀 Execução via terminal

```bash
# Para macacos-prego
python /home/rosales/Repos/2025-2A-T08-EC11-G02/notebooks/syntethic_data/generator_monkey.py

# Para jaguatiricas
python /home/rosales/Repos/2025-2A-T08-EC11-G02/notebooks/syntethic_data/generator_ocelot.py
```

### 💻 Execução via Jupyter Notebook

Abra o arquivo:

```
/home/rosales/Repos/2025-2A-T08-EC11-G02/notebooks/syntethic_data/map_plotting.ipynb
```

Execute as células para:
- Carregar as trajetórias reais e sintéticas.
- Gerar o mapa de calor ou dispersão.
- Validar visualmente a coerência espacial.

---

## 6. Saídas Geradas

| Tipo     | Arquivo                        | Descrição                                    |
| -------- | ------------------------------ | -------------------------------------------- |
| CSV      | `pooled_sintetico.csv`         | Trajetória sintética (`timestamp, lat, lon`). |
| PNG      | `pooled_real_vs_sintetico.png` | Gráfico comparativo (reais × simulados).     |
| Notebook | `map_plotting.ipynb`           | Geração e análise visual de mapas.           |


## 7. Aplicações e Benefícios

- **Reconstrução de trajetórias** em períodos sem GPS.
- **Criação de datasets anonimizados** preservando estatísticas reais.
- **Treinamento e teste de modelos preditivos** (LSTM, RNN, Transformers).
- **Simulações ecológicas e espaciais** com controle temporal e reprodutibilidade.
- **Visualização científica** clara e validável.

## 8. Desmonstração

![Dados sinteticos alegria](../../../../static/img//dados-sinteticos/alegria%20agosto_real_vs_synth1.png)
![Dados sinteticos 10000](../../../../static/img//dados-sinteticos/pooled_real_vs_sintetico.png)
![Ploatagem real](../../../../static/img//dados-sinteticos/plot_real_map.png)