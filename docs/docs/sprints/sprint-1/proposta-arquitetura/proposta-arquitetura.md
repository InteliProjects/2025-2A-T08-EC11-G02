---
id: proposta-arquitetura
title: Proposta de Arquitetura
sidebar_label: Proposta de Arquitetura
sidebar_position: 2
---

## Introdução

Este documento apresenta a proposta de arquitetura para o sistema de monitoramento e análise de dados provenientes das coleiras dos animais. A arquitetura foi desenhada para garantir robustez, escalabilidade, facilidade de manutenção e aderência às melhores práticas de engenharia de software, utilizando tecnologias modernas como PostgreSQL, Drizzle ORM e Next.js.

Esta proposta considera que a camada de persistência e APIs será implementada no backend do Next.js, enquanto a camada de apresentação será o frontend do Next.js. Caso sejam necessárias análises avançadas (ex: machine learning), estas serão realizadas por um serviço isolado, preferencialmente em Python, que se comunica com o backend principal.

## Visão Geral da Arquitetura

A solução será composta por quatro principais camadas:

1. **Camada de Ingestão de Dados**
2. **Camada de Persistência e Processamento**
3. **Camada de Apresentação (Frontend)**
4. **Serviço de Processamento/ML (Sanic)**

### 1. Camada de Ingestão de Dados

**Detalhamento:**
- O serviço de ingestão será implementado inicialmente via API REST, mas a arquitetura prevê fácil extensão para protocolos como MQTT, caso haja necessidade de ingestão em tempo real ou integração com dispositivos IoT.
- O microserviço de ingestão deve ser stateless e escalável horizontalmente, suportando alta disponibilidade e tolerância a falhas.
- A autenticação dos dispositivos pode ser implementada futuramente, mas o backend já deve prever integração com JWT para APIs internas.
- O serviço de ingestão valida a integridade e o formato dos dados recebidos, rejeitando dados inválidos e registrando logs estruturados para auditoria e troubleshooting.
- Após validação, os dados são encaminhados ao backend do Next.js para persistência e processamento.

### 2. Camada de Persistência e Processamento

**Detalhamento:**
- O backend do Next.js será responsável por expor APIs RESTful (incluindo BFF), realizar a persistência dos dados no PostgreSQL (via Drizzle ORM) e orquestrar integrações com outros serviços.
- Além do CRUD, o backend implementará lógica de negócio relevante, como validação de dados, cálculo de métricas, agregações e regras de negócio específicas.
- O BFF será utilizado principalmente para abstrair o acesso ao banco de dados e, quando necessário, para consumir resultados já persistidos do serviço de ML.
- O backend utilizará autenticação baseada em JWT para proteger as APIs.
- O uso de cache (ex: Redis) pode ser avaliado futuramente, caso haja necessidade de otimizar consultas recorrentes ou pesadas.

### 3. Camada de Apresentação (Frontend)

**Detalhamento:**
- O frontend será utilizado por um único perfil de usuário (analista), simplificando a lógica de autenticação e navegação.
- Para visualização de mapas, usaremos soluções gratuitas como Leaflet com tiles do OpenStreetMap, evitando custos adicionais.

### 4. Serviço de Processamento/ML (Sanic)

- O serviço de ML será implementado em Python utilizando o framework Sanic, focado em alta performance para APIs assíncronas.
- As análises serão triggadas automaticamente pela ingestão de novos dados, e os resultados persistidos para posterior consumo pelo backend do Next.js.
- Seguindo boas práticas de arquitetura, o serviço de ML utilizará o mesmo banco de dados PostgreSQL compartilhado com o backend, facilitando a integração, consistência e manutenção dos dados.
- O serviço de ML será desacoplado, podendo ser escalado independentemente conforme a demanda de processamento.

## Princípios e Boas Práticas

- Escalabilidade horizontal, logs estruturados, autenticação JWT, testes automatizados, documentação de APIs, resiliência e integração desacoplada entre serviços.

## Fluxo de Dados

1. Coleiras enviam dados para a API de ingestão.
2. Dados são validados e armazenados no PostgreSQL.
3. Processos assíncronos calculam métricas e insights.
4. Aplicação Next.js consome as APIs para exibir dashboards, mapas e notificações em tempo real.

## Diagrama de Sequência do Fluxo de Dados

```mermaid
sequenceDiagram
	participant Collar as Coleira
	participant Ingest as Serviço de Ingestão
	participant Backend as Next.js Backend (REST/BFF)
	participant DB as PostgreSQL
	participant ML as Serviço de Processamento/ML (Python)
	participant Front as Next.js Frontend

	Collar->>Ingest: Envia dados (sensores, GPS, etc)
	Ingest->>Backend: Valida e repassa dados
	Backend->>DB: Persiste dados via Drizzle ORM
	Backend-->>ML: Solicita análise avançada
	ML-->>Backend: Retorna insights/resultados
	Front->>Backend: Requisições REST (dashboard, mapas, notificações)
	Backend->>DB: Consulta dados
	Backend->>Front: Retorna dados, métricas e insights
```

**Fluxo detalhado:**
1. Coleiras enviam dados para o serviço de ingestão.
2. O serviço de ingestão valida e repassa os dados ao backend do Next.js.
3. O backend do Next.js armazena os dados no PostgreSQL e, se necessário, aciona o serviço de processamento avançado.
4. O serviço de processamento retorna resultados/insights ao backend, que os armazena e disponibiliza via API.
5. O frontend Next.js consome as APIs para exibir dashboards, mapas e notificações em tempo real.

## Conclusão

A arquitetura proposta garante robustez, escalabilidade e facilidade de evolução, alinhando-se aos requisitos do sistema e às melhores práticas de engenharia. O uso de PostgreSQL, Drizzle ORM e Next.js proporciona uma base sólida, moderna e eficiente para o desenvolvimento e operação do sistema.
