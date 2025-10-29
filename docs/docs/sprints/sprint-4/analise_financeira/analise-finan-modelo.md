---
title: Análise Financeira
sidebar_label: Análise Financeira
sidebar_position: 1
description: Análise exploratória de dados de telemetria de macaco-prego no Pantanal
---

# Análise Financeira do Modelo Preditivo para Monitoramento de Fauna

## Introdução

&emsp;Esta análise financeira detalha a viabilidade e o potencial de retorno do desenvolvimento de um modelo preditivo para o monitoramento de animais selvagens. O projeto, desenvolvido para Sauá consultoria ambiental, visa otimizar a utilização de coleiras de rastreamento, antecipando os movimentos dos animais e identificando potenciais riscos, como a aproximação de rodovias ou zonas de caça ilegal. A implementação deste modelo preditivo representa um avanço significativo em relação ao monitoramento reativo, proporcionando uma ferramenta proativa para a conservação da vida selvagem e a otimização dos recursos da consultoria.

&emsp;A análise abrange a proposta de valor do projeto, os custos associados ao desenvolvimento de um protótipo (Prova de Conceito - PoC), a precificação do serviço e o impacto potencial no valor da empresa de consultoria.

## Value Proposition Canvas: Como iremos gerar valor para o projeto?

&emsp;A implementação do modelo preditivo agrega valor substancial às operações da consultora ambiental, com benefícios diretos para seus clientes e para a fauna monitorada. A proposta de valor se sustenta em seus pilares principais, tais como o da imagem abaixo:

![Canvas Proposta de Valor](../../../../static/img/value-proposition-canvas.png)

### Fator I: Eficiência Operacional e Redução de Custos

&emsp;O modelo preditivo permite uma alocação mais inteligente dos recursos de campo. Ao prever as trajetórias prováveis dos animais, a necessidade de equipes de monitoramento constante em áreas de baixo risco é reduzida, permitindo o direcionamento de esforços para zonas de maior probabilidade de incidentes. Isso se traduz em:

- Otimização da Mão de Obra: Redução de horas de trabalho de biólogos e técnicos em campo, que podem ser alocados em outras atividades estratégicas.

- Diminuição de Custos Logísticos: Economia com combustível, manutenção de veículos e outros custos associados ao deslocamento de equipes.

- Aumento da Vida Útil dos Equipamentos: Otimização do uso das coleiras de rastreamento e outros equipamentos de campo.

### Fator II: Mitigação de Riscos e Aumento da Eficácia na Proteção Animal

&emsp;A capacidade de antecipar o comportamento dos animais eleva a eficácia das medidas de proteção, gerando um valor inestimável para a conservação e para a reputação da consultoria. Os principais benefícios incluem:

- Prevenção de Acidentes e Perdas: Alertas preditivos sobre a movimentação de animais em direção a rodovias, áreas agrícolas ou zonas de caça permitem a implementação de ações preventivas, como o acionamento de equipes para afugentamento ou a comunicação com concessionárias de rodovias.

- Melhoria na Tomada de Decisão: Fornecimento de dados e insights que embasam a tomada de decisões estratégicas sobre o manejo da fauna e a gestão de áreas de conservação.

- Diferencial Competitivo: A oferta de um serviço de monitoramento proativo e tecnológico posiciona a consultoria como líder de mercado, agregando valor à sua marca e atraindo novos clientes.

## Análise Financeira: Protótipo (Poc)

&emsp;Para validar a eficácia do modelo preditivo, propõe-se o desenvolvimento de uma Prova de Conceito (PoC). Esta fase inicial terá como objetivo desenvolver e treinar o modelo com um conjunto de dados limitado, demonstrando sua capacidade de prever os movimentos de um grupo específico de animais.

## Desenvolvimento de Software: Custo médio da mão de obra

&emsp;A equipe mínima para o desenvolvimento da PoC será composta por um Cientista de Dados Sênior e um Engenheiro de Machine Learning Sênior, trabalhando em regime de meio período por um período estimado de 3 meses.

| Função                 | Quantidade | Meses | Salário Mensal | Valor Final    | Fonte                |
| ---------------------  | ---------- | ----- | -------------- | -------------- | -------------------- |
| Cientista de Dados Sênior | 1          | 3     | R$ 12.000,00    | R$ 36.000,00   | [GlassDoor](https://www.glassdoor.com.br/Sal%C3%A1rios/cientista-de-dados-sal%C3%A1rio-SRCH_KO0,18.htm) |
| Engenheiro de Machine Learning Sênior	 | 1          | 3     | R$ 10.000,00    | R$ 30.000,00   | [GlassDoor](https://www.glassdoor.com.br/Sal%C3%A1rios/engenheiro-de-machine-learning-sal%C3%A1rio-SRCH_KO0,30.htm)
| **Total**              |            |       |                | **R$ 66.000,00** |                    |

>Nota: Ao clicar no nome dos sites na coluna "**Fontes**", onde pesquisamos, você será redirecionado diretamente para visualizar os dados da média salarial de cada profissão em questão.

>Data da pesquisa: 24/09/2025

## Infraestrutura: Custo médio com os custos do deploy e armazenamento do modelo

| Serviço de Nuvem | Custo Mensal Estimado | Duração do Projeto | Custo Total |
| :--- | :--- | :--- | :--- |
| Armazenamento de Dados (ex: S3, Cloud Storage) | R$ 200 | 3 meses | R$ 600 |
| Treinamento do Modelo (Uso de instâncias de GPU) | R$ 1.500 (uso pontual) | - | R$ 1.500 |
| Deploy do Modelo (Servidor para inferência) | R$ 500 | 3 meses | R$ 1.500 |
| **Custo Total com Infraestrutura** | | | **R$ 3.600** |

>Nota I: Os custos de treinamento podem variar significativamente dependendo da complexidade do modelo e do volume de dados.

>Nota II: As fontes da pesquisa feita para o custo de infraestrutura foram feitas a partir da calculadora de preços de três empresas que oferecem o melhor preço no mercado: [Google Cloud](https://cloud.google.com/products/calculator/?utm_source=google&utm_medium=cpc&utm_campaign=latam-BR-all-pt-dr-BKWS-all-all-trial-p-dr-1707800-LUAC0014411&utm_content=text-ad-none-any-DEV_c-CRE_534950712418-ADGP_Hybrid+%7C+BKWS+-+PHR+%7C+Txt_GCP-Price+Calculator-KWID_43700071226328618-kwd-527030757336&utm_term=KW_google%20cloud%20platform%20pricing%20calculator-ST_google+cloud+platform+pricing+calculator&gad_source=1&gclid=Cj0KCQjwn9y1BhC2ARIsAG5IY-6JiY0ScOr-yHDcpRZh_r15BxP9dBPXCe7JVaEZTPqJbRbdtnIEzc8aAtZLEALw_wcB&gclsrc=aw.ds), [Azure](https://azure.microsoft.com/en-us/pricing/calculator/), [AWS](https://calculator.aws/#/) e [IBM](https://www.ibm.com/watson). 

>Data da pesquisa: 24/09/2025

### Custo total do protótipo

&emsp;O custo total para o desenvolvimento da Prova de Conceito é a soma dos custos de mão de obra e infraestrutura.

| Descrição                            | Valor             |
| ------------------------------------ | ----------------  |
| Custos relacionados a mão de obra    | **R$ 66.000,00**  |
| Custos relacionados a infraestrutura | **R$ 3.600,00**   |
| Custo total para implementação       | **R$ 69.600,00** |

### Valor final: Margem de Lucro + Imposto da Nota Fiscal

&emsp;Ao calcular a margem de lucro, consideramos que ela pode variar um pouco, geralmente ficando entre 10% e 20%. Dado que o aporte para um protótipo de um sistema de localização preditiva com IA com arquitetura em nuvem tende a ser caro, é prudente evitar a cobrança de um valor muito elevado. Portanto, calculamos a margem de lucro considerando uma taxa mínima de 10%.

&emsp;Além disso, é importante considerar os impostos de emissão da nota fiscal, que no Brasil representam cerca de 18% do valor total do serviço ou produto. Esse imposto é obrigatório e deve ser incluído no cálculo do valor final para garantir a conformidade fiscal e evitar problemas legais futuros.

&emsp; Para calcular o imposto, utilizamos o método de cálculo "Por dentro". Esse método considera o imposto como parte integrante do valor do produto ou serviço. O resultado é um aumento na alíquota real e no preço final do produto. Por exemplo, se uma camisa custa R$ 100,00, o cálculo do imposto "Por dentro" seria feito da seguinte forma: 100,00 / (1-0,18) = R$ 121,95. Esse cálculo foi aplicado na adição do imposto em nosso projeto. Para mais informações, você pode conferir o artigo sobre [Cálculo "por dentro" X "por fora"](https://www.portaldaindustria.com.br/cni/canais/reforma-tributaria/infograficos/calculo-por-dentro-x-por-fora/).

| Descrição | + Lucro (10%) | Custos + Lucro | Impostos de emissão da NF (18%) | Valor final |
| --------- | ------------- | -------------- | ------------------------------- | ----------- |
| Custos para a implementação do protótipo | R$ 6.900,00 | R$ 76.500,00 | R$ 16.792,68 | R$ 93.292,68 | 

## Análise de Viabilidade Financeira

&emsp;A viabilidade financeira do projeto se estende para além do retorno direto da venda da PoC. A internalização e a aplicação contínua do modelo preditivo nas operações da consultoria geram valor a longo prazo.

### Impacto no Valor da Empresa

&emsp;A adoção de tecnologias inovadoras como o modelo preditivo tem um impacto direto e positivo no valuation da consultoria ambiental. Este impacto se manifesta de diversas formas:

- Aumento da Margem de Lucro: A otimização das operações de campo, com a consequente redução de custos, levará a um aumento da margem de lucro dos projetos de monitoramento, impactando positivamente o resultado financeiro da empresa.

- Escalabilidade dos Serviços: Com processos mais eficientes, a consultoria poderá assumir um número maior de projetos sem a necessidade de aumentar proporcionalmente sua equipe de campo, garantindo um crescimento mais escalável.

- Propriedade Intelectual: O desenvolvimento de um modelo preditivo próprio e eficaz gera um ativo de propriedade intelectual que valoriza a empresa. Este ativo pode, futuramente, ser licenciado ou vendido.

- Fortalecimento da Marca e Reputação: A associação da marca a práticas inovadoras e de alta tecnologia atrai talentos, clientes e potenciais investidores, solidificando a posição da empresa como líder de mercado.

- Novas Linhas de Receita: O modelo preditivo pode ser oferecido como um serviço premium ou como um produto de software como serviço (SaaS) para outras organizações do setor, criando uma nova fonte de receita.

## Conclusão

&emsp;A análise financeira demonstra que o desenvolvimento de um modelo preditivo para o monitoramento de fauna é um projeto com alta viabilidade e potencial de retorno. O investimento inicial na Prova de Conceito, estimado em R$ 54.600, pode ser recuperado já na primeira venda do serviço.

&emsp;A longo prazo, os benefícios intangíveis, como o fortalecimento da marca, a criação de propriedade intelectual e a otimização das operações, contribuirão significativamente para o aumento do valor de mercado da consultoria ambiental. A implementação deste projeto não é apenas um avanço tecnológico, mas um investimento estratégico que garantirá a competitividade e a liderança da empresa no futuro da conservação ambiental.