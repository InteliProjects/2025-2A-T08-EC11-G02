---
title: Macaco Prego
sidebar_label: Macaco Prego
sidebar_position: 1
description: Análise exploratória de dados de telemetria de macaco-prego no Pantanal
---

# Análise de Dados - Macaco Prego

## Objetivo da Análise

Preparação e análise de dados de monitoramento de animais que utilizam coleiras com GPS, visando entender os comportamentos dos animais para desenvolvimento de modelo preditivo.

## Dataset

O dataset foi construído a partir da agregação de múltiplos arquivos TXT contendo dados de telemetria de um macaco-prego monitorado no Pantanal (MS). Após o tratamento inicial dos dados, obtivemos:

- **Período de monitoramento**: 14/12/2021 a 11/03/2024 (~2 anos)
- **Total de registros válidos**: 5.734 registros
- **Localização**: Pantanal, Mato Grosso do Sul (Lat: -19,17°, Lon: -57,56°)
- **Área monitorada**: Aproximadamente 3km de raio

### Estrutura dos Dados

| Campo | Descrição |
|-------|-----------|
| `datetime` | Data e hora da coleta |
| `Modelo` | Modelo da coleira (TIGRINUS) |
| `Modulo` | Identificador do módulo (G002006) |
| `Latitude` | Coordenada geográfica (graus) |
| `Longitude` | Coordenada geográfica (graus) |
| `Temperatura` | Temperatura do sensor (°C) |

## Tratamento dos Dados

### Limpeza Realizada

1. **Remoção de registros inválidos**: Eliminação de linhas com coordenadas (0,0) e dados corrompidos
2. **Tratamento de outliers de temperatura**: Valores fora da faixa -20°C a 60°C foram removidos
3. **Remoção de duplicatas**: 307 registros duplicados foram eliminados
4. **Criação de variáveis derivadas**:
   - `delta_t`: Intervalo de tempo entre registros consecutivos (minutos)
   - `dist_m`: Distância percorrida entre pontos consecutivos (metros)
   - `velocidade_mps`: Velocidade instantânea (m/s)
   - `comportamento`: Classificação baseada em limites de velocidade

## Análise Exploratória

### Padrões Temporais

#### Temperatura
- **Média**: 34,6°C
- **Variação**: 25,4°C a 43,0°C
- **Padrão comportamental por temperatura**:
  - 25-28°C: Predominância de repouso
  - 29-35°C: Maior equilíbrio entre atividades (faixa de maior atividade)
  - 36-43°C: Forrageio mantido, mas locomoção reduzida (adaptação ao calor)

#### Frequência de Coleta
- **Intervalo típico**: ~45 minutos entre registros
- **Gaps ocasionais**: Algumas horas ou dias sem coleta
- **Média geral**: 205 minutos (devido aos gaps)

### Movimento e Velocidade

#### Distâncias
- **Mediana**: ~63 metros entre pontos consecutivos
- **75º percentil**: ~155 metros
- **Máximo**: ~6 km (possíveis erros de GPS)

#### Velocidade
- **Mediana**: 0,026 m/s (~0,09 km/h)
- **95º percentil**: 0,44 m/s (~1,6 km/h)
- **Interpretação**: Animal geralmente parado ou em movimento lento

### Classificação de Comportamentos

Baseada em limites de velocidade:

| Comportamento | Critério | Percentual |
|---------------|----------|------------|
| **Parado** | < 0,05 m/s | 67% |
| **Forrageio** | 0,05-0,5 m/s | 28% |
| **Locomovendo** | 0,5-2,5 m/s | 3% |
| **Outliers** | > 2,5 m/s | < 2% |

## Padrões Comportamentais

### Ciclo Diário

- **Picos de atividade**: 9h-11h (manhã) e 17h-19h (tarde)
- **Repouso**: 12h-15h (meio-dia, devido ao calor)
- **Padrão**: Evitação das horas mais quentes do dia

![Distribuição dos comportamentos](/img/analise-macaco/distribuicao-comportamentos.png)

![Comportamentos por hora do dia](/img/analise-macaco/comportamentos-hora.png)

### Ciclo Sazonal

#### Estação Chuvosa (Nov-Mar)
- Maior atividade geral
- Mais deslocamentos e forrageio
- **Distância média diária**: ~2 km (picos > 20 km)
- **Área de vida (MCP-99%)**: ~6,4 km²

#### Estação Seca (Abr-Out)
- Predomínio de comportamento sedentário (>90% parado)
- **Distância média diária**: ~1 km
- **Área de vida (MCP-99%)**: ~2,2 km²

![Comportamentos por mês](/img/analise-macaco/comportamentos-mes.png)

![Comportamentos por temperatura](/img/analise-macaco/comportamentos-temperatura.png)

![Comportamentos por estação](/img/analise-macaco/comportamentos-estacao.png)

![Comportamentos por mês e estação](/img/analise-macaco/comportamentos-mes-estacao.png)

### Uso do Espaço

- **Estratégia territorial**: Exploração de diferentes núcleos na área monitorada
- **Diferença sazonal**: Área de vida na chuva ~3x maior que na seca
- **Adaptação**: Restrição territorial na seca para economia de energia

![Movimentação GPS](/img/analise-macaco/movimentacao-gps.png)

![Distância por dia](/img/analise-macaco/distancia-dia.png)

![Distância por estação](/img/analise-macaco/distancia-estacao.png)

![Área de vida por estação](/img/analise-macaco/area-vida-estacao.png)

## Modelo Preditivo

### Random Forest Classifier

Desenvolvido modelo para predição de comportamentos usando as seguintes features:

| Feature | Importância |
|---------|-------------|
| Aceleração | ~34% |
| Intervalo temporal (delta_t) | ~29% |
| Distância percorrida | ~22% |
| Temperatura/Hora/Mês | ~15% |

### Desempenho
- O modelo consegue classificar comportamentos básicos usando apenas dados de GPS e tempo
- Maior dificuldade na separação entre "forrageio" e "locomoção" devido à sobreposição nas faixas de velocidade

![Importância das features](/img/analise-macaco/importancia-features.png)

## Principais Insights

### 1. Adaptação Térmica
O macaco-prego demonstra clara adaptação comportamental às variações de temperatura, concentrando atividades nos períodos mais frescos do dia.

### 2. Estratégia Sazonal
- **Chuva**: Exploração ampla, maior gasto energético, aproveitamento de recursos abundantes
- **Seca**: Conservação energética, território restrito, atividade reduzida

### 3. Padrão de Atividade
A predominância de comportamento "parado" (67%) é típica de primatas que alternam entre períodos de descanso e atividade intensa.

### 4. Eficiência Energética
Os padrões observados sugerem estratégias evolutivas de conservação energética, especialmente durante períodos de escassez de recursos.

## Conclusões

A análise confirma que o comportamento do macaco-prego é fortemente influenciado por:

1. **Fatores ambientais**: Temperatura e sazonalidade
2. **Ritmo circadiano**: Evitação de atividade nas horas mais quentes
3. **Disponibilidade de recursos**: Maior mobilidade na época de chuvas

Os dados demonstram adaptações comportamentais sofisticadas às condições do Pantanal, com o animal otimizando seu gasto energético conforme as condições ambientais. O modelo preditivo desenvolvido oferece base sólida para compreensão e monitoramento de comportamentos de primatas em ambiente natural.
