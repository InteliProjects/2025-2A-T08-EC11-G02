---
title: Jaguatirica
sidebar_label: Jaguatirica
sidebar_position: 2
description: Análise exploratória de dados de telemetria de jaguatirica no Pantanal
---

# Análise de Dados - Jaguatirica

## Objetivo da Análise

Preparação e análise de dados de monitoramento de jaguatiricas com coleiras de GPS, visando compreender padrões de deslocamento, comportamento espacial e desenvolver modelos preditivos de movimentação.

## Dataset

O dataset foi construído a partir de registros de telemetria coletados por coleiras instaladas em uma jaguatirica no Pantanal (MS). Após o tratamento inicial dos dados, obtivemos:

- **Período de monitoramento**: 25/11/2015 a 07/06/2016 (~194 dias)
- **Total de registros válidos**: 9.376 registros
- **Localização**: Pantanal, Mato Grosso do Sul (Lat: -19,07°, Lon: -56,80°)
- **Área monitorada**: Aproximadamente 2,8 km de raio

### Estrutura dos Dados

| Campo                   | Descrição                                                     |
| ----------------------- | ------------------------------------------------------------- |
| `timestamp`             | Data e hora da coleta (criada a partir de `date` + `time`)    |
| `date`                  | Data original registrada pela coleira                         |
| `time`                  | Hora original registrada pela coleira                         |
| `latitude`              | Coordenada geográfica (graus decimais)                        |
| `longitude`             | Coordenada geográfica (graus decimais)                        |
| `altitude`              | Altitude em metros                                            |
| `speed`                 | Velocidade registrada (cm/s ou m/s, conforme calibração)      |
| `course`                | Curso/azimute (graus, direção do movimento)                   |
| `distance`              | Distância percorrida entre pontos consecutivos (m)            |
| `id`                    | Identificador do indivíduo (ocelote)                          |
| `essential`             | Flag de registros essenciais (qualidade/validação)            |
| `step_length`           | Distância em linha reta entre pontos consecutivos (calculada) |
| `turning_angle`         | Ângulo de mudança de direção (calculado)                      |
| `max_displacement_24h`  | Deslocamento máximo em uma janela de 24h (variável alvo)      |
| `hour`                  | Hora do dia (extraída de `timestamp`)                         |
| `day_of_week`           | Dia da semana (0=segunda, 6=domingo)                          |
| `month`                 | Mês do ano (1–12)                                             |
| `unnamed:0`             | Índice automático do CSV (não relevante)                      |
| `prev_lat` / `prev_lon` | Latitude/Longitude do ponto anterior                          |
| `prev_course`           | Curso anterior (auxiliar para cálculo de ângulo)              |
| `type`                  | Tipo de registro (ex.: fix, mensagem, etc.)                   |

## Tratamento dos Dados

### Limpeza Realizada

- Padronização das colunas de **data e hora** em um único campo `timestamp`.
- Uniformização de nomes de colunas e conversão de variáveis numéricas.
- Preenchimento de valores nulos com zero.
- Previsão de **remoção de outliers de velocidade** (> 60 km/h), mas filtro não executado.
- Criação de variáveis auxiliares (`step_length`, `turning_angle`) para análise de movimento.
- Exclusão de registros sem valor válido de `max_displacement_24h`.

### Frequência de Coleta

- **Intervalo típico (mediana)**: ~5 minutos entre registros
- **Gaps ocasionais**: até ~98 dias sem coleta
- **Média geral**: ~30 minutos (influenciada por gaps longos)

## Análise Exploratória

### Movimento e Velocidade

#### Distâncias

- **Mediana**: ~24 metros entre pontos consecutivos
- **75º percentil**: ~61 metros
- **Máximo**: ~1,8 km (possíveis erros de GPS)

#### Velocidade

- **Mediana**: 0 m/s (animal parado na maioria dos registros)
- **95º percentil**: ~6,3 m/s (~22,7 km/h)
- **Máximo**: 25,4 m/s (~91 km/h) → provável erro de sensor

# Tragetória

![Tragetória](../../../../static/img/analise-ocelot/trajectory_ocelot.png)

# Velocidade média

![Velocidade média](../../../../static/img/analise-ocelot/speed_ocelot.png)

# Mapa de calor de atividade

![Mapa de Calor](../../../../static/img/analise-ocelot/geo_ocelot.png)

## Modelagem e Resultados

### Construção do Modelo

A modelagem do deslocamento máximo em 24h foi baseada em variáveis temporais e de movimento.

- **Features**:
  - Temporais: `hour`, `day_of_week`, `month`
  - Movimento: `step_length`, `turning_angle`
  - Outras: `speed`, `distance`, atributos ambientais simulados
- **Target**: `max_displacement_24h`

Os dados foram normalizados com **StandardScaler** e preparados em sequências temporais para treinamento de redes neurais.

#### Modelos Testados

1. **LSTM (Long Short-Term Memory)**

   - Captura dependências temporais em séries.
   - Perda: **MSE**
   - Otimizador: **Adam**

2. **HMM + Random Forest (híbrido)**
   - **HMM**: identificação de estados ocultos de movimento.
   - Estados adicionados como feature.
   - **Random Forest Regressor**: aprendizado supervisionado com robustez a ruído.

### Resultados Obtidos

- **LSTM**

  - MAE: 483,69 m
  - RMSE: 658,25 m

- **Híbrido (HMM + Random Forest)**
  - MAE: 465,36 m
  - RMSE: 642,26 m

### Interpretação

O modelo híbrido apresentou desempenho ligeiramente superior ao LSTM puro, indicando que a inclusão de estados latentes via HMM contribuiu para melhor captura de padrões de movimento.

Isso reforça o potencial do uso de modelos híbridos em ecologia comportamental, permitindo previsões mais consistentes do deslocamento de grandes felinos em ambientes naturais.

---
