---
id: requisitos
title: Requisitos do Sistema
sidebar_label: Requisitos
sidebar_position: 1
---

## Introdução

Este documento descreve os requisitos funcionais e não funcionais do sistema. O objetivo é registrar, de forma clara e organizada, as funcionalidades esperadas (RF) e as características de qualidade ou restrições técnicas (RNF) que o sistema deve atender. Os requisitos foram baseados nos entedimento de projeto, que vamos desenvolver um sistema para ajudar na visualização e análise dos dados coletados pela coleiras nos animais.

**Requisitos Funcionais (RF)** são declarações que descrevem **o que o sistema deve fazer**. Eles definem funcionalidades, comportamentos e serviços que precisam estar presentes para que o sistema atenda aos objetivos do projeto.

**Requisitos Não Funcionais (RNF)** descrevem **como o sistema deve se comportar** e quais critérios de qualidade ele deve cumprir.  
Eles tratam de desempenho, segurança, usabilidade, disponibilidade, escalabilidade e outras restrições técnicas.


## Requisitos Funcionais

RF-01 - O sistema deve receber dados da coleira (GPS, deslocamento, timestamps e outros sensores) através de um canal definido.

RF-02 - O sistema deve validar a integridade e o formato dos dados recebidos.

RF-03 - A partir dos dados recebidos, o sistema deve calcular métricas como deslocamento, distância total percorrida, velocidade média e áreas de permanência dos animais.

RF-04 - O sistema deve mapear as rotas percorridas pelos animais.

RF-05 - O sistema deve realizar análises preditivas sobre padrões de movimento.

RF-06 - O sistema deve gerar insights automáticos, como comportamentos fora do padrão, áreas de risco frequentes e diminuição de atividade.

RF-07 - O sistema deve permitir filtros por animal, data, tipo de evento e localização.

RF-08 - O sistema deve notificar automaticamente quando for detectado um padrão atípico ou risco.

## Requisitos Não Funcionais

RNF-01 - Novos dados devem aparecer no dashboard em ≤ X s após recebimento.

RNF-02 - Tempo de carregamento do dashboard ≤ X s para consultas de até 30 dias / 1 milhão de pontos.

RNF-03 - Sustentar ≥ 5.000 eventos/min continuamente e ≥ 20.000 eventos/min por 5 min em picos de dados, sem perda de dados.

RNF-04 - Serviço com escalamento horizontal, paginação nas APIs, consultas longas com agregação por nível de zoom.

RNF-05 - UI responsiva (desktop/tablet), mapas com legenda clara e cores consistentes.

RNF-06 - Logs estruturados, incluindo métricas de ingestão/s, latência, erro.

RNF-07 - Cobertura de testes ≥ 70%, documentação de APIs.

## Conclusão

A definição clara dos requisitos funcionais e não funcionais é fundamental para orientar o desenvolvimento e a implementação do sistema. Os requisitos funcionais garantem que o sistema atenda às necessidades de monitoramento e os não funcionais asseguram a qualidade, desempenho, segurança e escalabilidade da solução. etc....

Este conjunto de requisitos documentado vai guiar as próximas etapas do projeto, minimizar riscos e assegurar que o produto final atenda às expectativas dos usuários e às especificidades do ambiente de operação.