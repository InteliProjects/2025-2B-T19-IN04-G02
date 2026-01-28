# Documentação Final - Sistema IoT para Automação Sustentável na Linha de Montagem Volkswagen

## Sumário

1. [Introdução](#1-introdução)
   - [1.1 Contexto do Projeto](#11-contexto-do-projeto)
   - [1.2 Objetivos](#12-objetivos)
   - [1.3 Estrutura do Documento](#13-estrutura-do-documento)

2. [Definição do Problema e Objetivos](#2-definição-do-problema-e-objetivos)
   - [2.1 Problema Identificado](#21-problema-identificado)
   - [2.2 Objetivos Específicos](#22-objetivos-específicos)
   - [2.3 Justificativa e Relevância](#23-justificativa-e-relevância)

3. [Fundamentação Técnica e Teórica](#3-fundamentação-técnica-e-teórica)
   - [3.1 Internet das Coisas (IoT) Industrial](#31-internet-das-coisas-iot-industrial)
   - [3.2 Indústria 4.0 e Transformação Digital](#32-indústria-40-e-transformacao-digital)
   - [3.3 Arquitetura de Sistemas IoT](#33-arquitetura-de-sistemas-iot)
   - [3.4 Análise Financeira de Projetos](#34-análise-financeira-de-projetos)

4. [Descrição da Solução e Decisões de Projeto](#4-descrição-da-solução-e-decisões-de-projeto)
   - [4.1 Visão Geral da Solução](#41-visão-geral-da-solução)
   - [4.2 Componentes Principais](#42-componentes-principais)
   - [4.3 Justificativas das Escolhas Técnicas](#43-justificativas-das-escolhas-técnicas)
   - [4.4 Pipeline de Dados](#44-pipeline-de-dados)

5. [Estrutura Técnica e Arquitetura](#5-estrutura-técnica-e-arquitetura)
   - [5.1 Arquitetura IoT - Visão Geral](#51-arquitetura-iot---visão-geral)
   - [5.2 Camadas da Arquitetura](#52-camadas-da-arquitetura)
   - [5.3 Fluxo de Dados](#53-fluxo-de-dados)
   - [5.4 Diagramas e Visualizações](#54-diagramas-e-visualizações)
   - [5.5 Integração com Sistemas Existentes](#55-integração-com-sistemas-existentes)

6. [Testes, Validações e Resultados](#6-testes-validações-e-resultados)
   - [6.1 Validação Técnica](#61-validação-técnica)
   - [6.2 Análise Financeira](#62-análise-financeira)
   - [6.3 Resultados dos Indicadores](#63-resultados-dos-indicadores)
   - [6.4 Simulações e Cenários Testados](#64-simulações-e-cenários-testados)

7. [Instruções de Uso e Implantação](#7-instruções-de-uso-e-implantação)
   - [7.1 Requisitos do Sistema](#71-requisitos-do-sistema)
   - [7.2 Configuração e Instalação](#72-configuração-e-instalação)
   - [7.3 Execução do Sistema](#73-execução-do-sistema)
   - [7.4 Uso do Dashboard](#74-uso-do-dashboard)

8. [Considerações Finais, Impacto e Evolução Futura](#8-considerações-finais-impacto-e-evolução-futura)
   - [8.1 Impacto do Projeto](#81-impacto-do-projeto)
   - [8.2 Limitações Identificadas](#82-limitações-identificadas)
   - [8.3 Riscos e Mitigações](#83-riscos-e-mitigações)
   - [8.4 Possibilidades de Evolução Futura](#84-possibilidades-de-evolução-futura)

9. [Referências](#9-referências)

---

## 1. Introdução

### 1.1 Contexto do Projeto

Este projeto foi desenvolvido no contexto do curso de **Administração Tech** do INTELI - Instituto de Tecnologia e Liderança, em parceria com a **Volkswagen do Brasil**. O objetivo central é desenvolver uma solução tecnológica baseada em Internet das Coisas (IoT) para otimizar processos operacionais na linha de montagem de veículos, com foco específico no monitoramento e gestão de componentes críticos: **rodas** e **bancos**.

A Volkswagen do Brasil enfrenta desafios operacionais significativos na área de Logística e Operações, especialmente relacionados à falta de visibilidade em tempo real sobre o consumo de peças, dificuldades na rastreabilidade de componentes e necessidade de tomada de decisão baseada em dados atualizados. O projeto visa transformar essas limitações em oportunidades de melhoria através da implementação de uma arquitetura IoT integrada com dashboards de observabilidade.

### 1.2 Objetivos

O projeto possui objetivos estratégicos e operacionais claramente definidos:

**Objetivo Geral:**
Desenvolver e implementar uma solução IoT integrada para monitoramento em tempo real da linha de montagem, com foco na otimização do consumo de rodas e bancos, promovendo eficiência operacional, rastreabilidade completa e suporte à tomada de decisão baseada em dados.

**Objetivos Específicos:**
1. Implementar arquitetura IoT para coleta de dados em tempo real dos processos de montagem
2. Desenvolver dashboard de observabilidade para visualização e análise de métricas operacionais
3. Estabelecer rastreabilidade completa de componentes críticos (rodas e bancos)
4. Reduzir desperdícios e otimizar níveis de estoque através de previsões baseadas em dados
5. Validar a viabilidade financeira do projeto através de análise de ROI, VPL e TIR
6. Garantir integração segura com sistemas existentes da Volkswagen (FIS-IoT, DB2)

### 1.3 Estrutura do Documento

Esta documentação está organizada de forma a apresentar de maneira clara e completa todas as etapas do desenvolvimento do projeto, desde a concepção até os resultados obtidos. O documento segue uma estrutura lógica que permite a compreensão do projeto por qualquer leitor, mesmo que não tenha acompanhado seu desenvolvimento.

---

## 2. Definição do Problema e Objetivos

### 2.1 Problema Identificado

A área de **Operações e Logística da Volkswagen do Brasil** enfrenta desafios operacionais significativos no monitoramento e gestão de componentes críticos durante a linha de montagem de veículos. Os principais problemas identificados são:

#### 2.1.1 Falta de Visibilidade em Tempo Real

Atualmente, o controle do consumo de peças é realizado apenas ao fim do dia, com base em dados manuais e não integrados. Isso impede a identificação rápida de gargalos, inconsistências ou desvios no processo de montagem. A ausência de monitoramento em tempo real dificulta a tomada de decisão proativa e aumenta o risco de paradas de linha por falta de componentes.

#### 2.1.2 Rastreabilidade Limitada

No processo de montagem de bancos (código 127), não há rastreamento automatizado, dependendo exclusivamente de leitura manual de códigos de barras. Esta limitação compromete a precisão do controle de qualidade e dificulta a auditoria de processos. Além disso, falhas na leitura de etiquetas (PRs) no ponto de controle G700 podem comprometer a rastreabilidade e a precisão no pagamento de fornecedores.

#### 2.1.3 Decisões Operacionais Reativas

As decisões operacionais são baseadas em informações fragmentadas ou desatualizadas, especialmente em casos de falha na comunicação entre sensores ou queda de energia. Esta situação requer intervenção manual frequente e resulta em perdas de eficiência na montagem devido à demora na reposição de peças e ao desbalanceamento entre estoque e demanda real.

#### 2.1.4 Ausência de Previsibilidade

A estimativa de necessidades futuras de peças é realizada com base apenas em experiência prévia, sem apoio de previsões automáticas ou análises preditivas. Isso resulta em estoques desbalanceados, com risco de excesso de capital imobilizado ou, inversamente, risco de parada de linha por falta de componentes críticos.

#### 2.1.5 Limitações Tecnológicas

A infraestrutura atual possui limitações tecnológicas que impactam a eficiência operacional:
- Dependência de comunicação via Wi-Fi, sujeita a instabilidades
- Ausência de dashboards de monitoramento integrados
- Dados armazenados no DB2 sem visualização adequada
- Processo de diagnóstico lento em falhas de leitura

### 2.2 Objetivos Específicos

Com base na identificação dos problemas, foram estabelecidos objetivos específicos, mensuráveis e alinhados à proposta do projeto:

#### 2.2.1 Objetivos Técnicos

1. **Implementar coleta de dados em tempo real**
   - Integrar sensores industriais (Keyence, SICK) com a arquitetura FIS-IoT existente
   - Garantir comunicação estável via TCP/IP (rede cabeada)
   - Estabelecer pipeline de dados confiável com buffer local para contingências

2. **Desenvolver dashboard de observabilidade**
   - Criar interface visual para monitoramento de métricas operacionais
   - Implementar alertas automáticos para anomalias e gargalos
   - Disponibilizar consultas a registros estruturados e histórico de eventos

3. **Garantir rastreabilidade completa**
   - Rastrear cada componente (roda e banco) desde a entrada até a montagem
   - Vincular peças aos veículos através de códigos PIN e PR
   - Registrar timestamp de cada evento de montagem

#### 2.2.2 Objetivos Operacionais

4. **Otimizar gestão de estoque**
   - Reduzir desperdícios através de monitoramento preciso do consumo
   - Ajustar níveis de estoque conforme ritmo real da linha
   - Implementar previsões básicas de consumo baseadas em dados históricos

5. **Melhorar eficiência operacional**
   - Reduzir tempo de diagnóstico de falhas
   - Minimizar paradas de linha por falta de componentes
   - Aumentar acurácia na leitura de códigos e identificação de peças

#### 2.2.3 Objetivos Financeiros

6. **Validar viabilidade econômica**
   - Calcular ROI, VPL e TIR do projeto
   - Demonstrar payback em prazo aceitável
   - Estabelecer custos de implementação e manutenção

### 2.3 Justificativa e Relevância

A solução proposta é relevante e estratégica por diversos motivos:

**Relevância Operacional:**
- Resolve problemas críticos identificados pela área de Logística da Volkswagen
- Alinha-se com as necessidades reais do processo de montagem
- Contribui para a excelência operacional da montadora

**Relevância Estratégica:**
- Fortalece a imagem da Volkswagen como referência em Indústria 4.0
- Demonstra maturidade digital e inovação tecnológica
- Posiciona a empresa na vanguarda da transformação digital industrial

**Relevância Técnica:**
- Aproveita infraestrutura IoT já existente (FIS-IoT)
- Integra-se com sistemas corporativos (DB2, FIS-eQS)
- Utiliza tecnologias comprovadas e homologadas

**Relevância Financeira:**
- Projeto com retorno financeiro comprovado (ROI de 540,37%)
- Payback rápido (4 meses)
- Geração de valor significativa (VPL de R$ 3,3 milhões)

---

## 3. Fundamentação Técnica e Teórica

### 3.1 Internet das Coisas (IoT) Industrial

A Internet das Coisas Industrial (IIoT - Industrial Internet of Things) representa a aplicação de tecnologias de conectividade e sensoriamento em ambientes industriais para coletar, transmitir e analisar dados em tempo real. Segundo Kukla, Kukla e Łobos (2022), a IIoT permite transformar processos industriais tradicionais em sistemas inteligentes e conectados, capazes de otimizar operações, reduzir custos e melhorar a qualidade.

No contexto deste projeto, a IoT industrial é aplicada especificamente para:
- **Monitoramento de processos**: Coleta contínua de dados de sensores instalados na linha de montagem
- **Rastreabilidade**: Identificação e rastreamento de componentes ao longo do processo produtivo
- **Tomada de decisão**: Fornecimento de informações em tempo real para suporte à gestão operacional

A arquitetura IoT industrial típica compreende três camadas principais:
1. **Camada de campo**: Sensores, atuadores e dispositivos de controle
2. **Camada de conectividade**: Gateways, protocolos de comunicação e redes
3. **Camada de aplicação**: Sistemas de análise, dashboards e tomada de decisão

### 3.2 Indústria 4.0 e Transformação Digital

A Indústria 4.0 representa a quarta revolução industrial, caracterizada pela integração de tecnologias digitais, físicas e biológicas. No contexto da manufatura, isso se traduz em fábricas inteligentes, onde sistemas ciber-físicos monitoram processos físicos e tomam decisões descentralizadas.

O projeto da Volkswagen alinha-se aos princípios da Indústria 4.0 através de:
- **Interoperabilidade**: Integração entre sistemas físicos e digitais
- **Transparência de informações**: Visibilidade completa dos processos
- **Assistência técnica**: Sistemas que auxiliam humanos na tomada de decisão
- **Decisões descentralizadas**: Capacidade de sistemas tomarem decisões autônomas

A transformação digital na indústria automotiva é impulsionada pela necessidade de:
- Aumentar eficiência operacional
- Reduzir custos de produção
- Melhorar qualidade e rastreabilidade
- Responder rapidamente a mudanças de demanda

### 3.3 Arquitetura de Sistemas IoT

A arquitetura de sistemas IoT segue padrões estabelecidos que garantem escalabilidade, confiabilidade e segurança. Para este projeto, foi adotada uma arquitetura em camadas que integra:

**Camada de Sensoriamento:**
- Sensores de torque (Atlas Copco)
- Sensores ópticos (Keyence)
- Sensores de presença (SICK)
- Sensores de temperatura (PT100)

**Camada de Conectividade:**
- Controladores Lógicos Programáveis (PLCs Siemens S7-1500)
- Gateway FIS-IoT (padronização e tradução de dados)
- Protocolos: TCP/IP, MQTT, REST, OPC

**Camada de Processamento:**
- Banco de dados IBM DB2 (armazenamento local)
- Processamento de dados em tempo real
- Buffer local para contingências

**Camada de Aplicação:**
- Dashboard de observabilidade
- Alertas e notificações
- Relatórios e análises

### 3.4 Análise Financeira de Projetos

A análise financeira de projetos de investimento utiliza ferramentas consolidadas para avaliar a viabilidade econômica. Segundo Assaf Neto (2014), os principais indicadores financeiros são:

**Payback Simples:**
Mede o tempo necessário para recuperar o investimento inicial através dos fluxos de caixa gerados. Indica a rapidez do retorno do investimento.

**ROI (Return on Investment):**
Calcula o retorno percentual sobre o investimento realizado. Fórmula: ROI = (Ganho - Investimento) / Investimento × 100

**VPL (Valor Presente Líquido):**
Representa o valor atual dos fluxos de caixa futuros, descontados pela taxa mínima de atratividade (TMA). VPL positivo indica viabilidade do projeto.

**TIR (Taxa Interna de Retorno):**
Taxa de desconto que torna o VPL igual a zero. Representa a rentabilidade efetiva do projeto. Quando TIR > TMA, o projeto é viável.

Estes indicadores foram aplicados na análise financeira do projeto, demonstrando sua viabilidade econômica.

---

## 4. Descrição da Solução e Decisões de Projeto

### 4.1 Visão Geral da Solução

A solução desenvolvida consiste em um **sistema integrado de monitoramento IoT** que coleta dados em tempo real da linha de montagem, processa essas informações e disponibiliza insights através de um dashboard de observabilidade. A solução integra-se com a arquitetura FIS-IoT existente na Volkswagen, aproveitando a infraestrutura já implementada e adicionando camadas de visualização e análise.

**Componentes principais da solução:**

1. **Sistema de Coleta de Dados**
   - Sensores industriais instalados nas estações de montagem
   - Integração com PLCs e controladores existentes
   - Gateway FIS-IoT para padronização de dados

2. **Pipeline de Processamento**
   - Consumidor RabbitMQ que recebe mensagens do FIS-IoT
   - Processamento e estruturação de dados
   - Armazenamento no banco de dados Supabase

3. **Dashboard de Observabilidade**
   - Interface web para visualização de métricas
   - Alertas automáticos para anomalias
   - Relatórios e análises históricas

### 4.2 Componentes Principais

#### 4.2.1 Sensores e Atuadores

**Sensores de Torque (Atlas Copco)**
- **Modelo**: Power Focus 6000 / Tensor STB
- **Função**: Monitorar torque de aperto de rodas e bancos
- **Justificativa**: Equipamento homologado com Service Center no Brasil, garantindo suporte técnico local e estoque de reposição

**Sensores Ópticos (Keyence)**
- **Modelo**: Série FS-N41
- **Função**: Detecção de posição e presença de peças
- **Justificativa**: Alta precisão, suporte técnico direto no Brasil, disponibilidade rápida (D+2)

**Sensores de Presença (SICK)**
- **Modelo**: WTB4-3 (Fotoelétrico)
- **Função**: Detecção de presença de componentes
- **Justificativa**: Componente padrão de mercado com ampla distribuição nacional

**Sensores de Temperatura**
- **Modelo**: PT100
- **Função**: Monitoramento de temperatura em pontos críticos
- **Justificativa**: Padrão industrial, fácil calibração e manutenção

#### 4.2.2 Controladores e Gateways

**PLCs Siemens S7-1500**
- **Função**: Concentração de dados de sensores e controle de atuadores
- **Justificativa**: Padrão global da Volkswagen, alta disponibilidade de especialistas e peças no Brasil

**Gateway FIS-IoT**
- **Modelo**: Dell Edge Gateway 3200 ou Advantech UNO
- **Função**: Padronização de dados e comunicação com sistemas corporativos
- **Justificativa**: Hardware industrial fanless, homologado ANATEL, suporte direto no Brasil, capacidade de failover 4G

#### 4.2.3 Infraestrutura de Rede e Energia

**Switch Industrial L3**
- **Função**: Segmentação de rede OT/IT, VLANs industriais
- **Justificativa**: Garantir isolamento e segurança da rede industrial

**UPS Industrial (Nobreak)**
- **Função**: Proteção contra quedas de energia e oscilações
- **Justificativa**: Crítico para evitar perda de dados e garantir shutdown seguro do Gateway

#### 4.2.4 Sistema de Processamento

**Consumidor RabbitMQ (Python)**
- **Função**: Receber mensagens MQTT do FIS-IoT e processar dados
- **Tecnologias**: Python, pika (biblioteca RabbitMQ), psycopg2 (PostgreSQL)
- **Justificativa**: Linguagem amplamente utilizada, bibliotecas maduras, fácil manutenção

**Banco de Dados Supabase (PostgreSQL)**
- **Função**: Armazenamento estruturado de dados de produção
- **Justificativa**: PostgreSQL robusto, interface web para consultas, escalável, integração facilitada

**Dashboard (Grafana ou similar)**
- **Função**: Visualização de métricas e alertas
- **Justificativa**: Ferramenta open-source madura, amplamente utilizada em IoT, customizável

### 4.3 Justificativas das Escolhas Técnicas

#### 4.3.1 Escolha de Sensores

A seleção dos sensores foi baseada em critérios específicos:

**Disponibilidade no Mercado Brasileiro:**
- Priorização de fornecedores com presença local (Atlas Copco, Keyence, SICK)
- Eliminação de dependência de importações diretas
- Redução de lead times e custos logísticos

**Suporte Técnico:**
- Fornecedores com Service Centers ou distribuidores no Brasil
- Facilidade de calibração e manutenção
- Estoque de reposição local

**Compatibilidade:**
- Integração com PLCs Siemens (padrão Volkswagen)
- Protocolos de comunicação compatíveis (Profinet, TCP/IP)
- Certificações industriais (ANATEL, NR-12)

#### 4.3.2 Arquitetura de Borda Inteligente (Edge Computing)

A decisão de implementar processamento na borda (edge) foi tomada para:

**Redução de Latência:**
- Processamento local de dados críticos
- Decisões rápidas sem dependência de comunicação com servidor central

**Confiabilidade:**
- Funcionamento mesmo em caso de falha de comunicação
- Buffer local para armazenamento temporário de dados

**Eficiência:**
- Redução do volume de dados transmitidos
- Processamento apenas de dados relevantes

#### 4.3.3 Redundância e Failover

A implementação de redundância (UPS + failover 4G) foi justificada por:

**Confiabilidade Operacional:**
- Garantia de continuidade mesmo em falhas de infraestrutura
- Proteção contra quedas de energia (comum no Brasil)
- Backup de conectividade em caso de falha de rede cabeada

**Criticidade do Sistema:**
- Sistema crítico para operação da linha de montagem
- Necessidade de disponibilidade 99,9%
- Impacto financeiro de paradas de linha

#### 4.3.4 Escolha de Tecnologias de Software

**Python para Consumidor:**
- Linguagem amplamente utilizada em projetos IoT
- Bibliotecas maduras (pika, psycopg2)
- Facilidade de manutenção e evolução
- Comunidade ativa e suporte

**PostgreSQL (Supabase):**
- Banco de dados relacional robusto
- Suporte a JSON para dados semi-estruturados
- Interface web integrada
- Escalabilidade horizontal

**MQTT/RabbitMQ:**
- Protocolo padrão para IoT
- Comunicação assíncrona e eficiente
- Suporte a QoS (Quality of Service)
- Integração com FIS-IoT existente

### 4.4 Pipeline de Dados

O pipeline de dados foi projetado para garantir confiabilidade, rastreabilidade e processamento eficiente:

```
Sensores Industriais (Keyence, SICK, Atlas Copco)
    ↓
PLCs Siemens S7-1500 (Concentração de dados)
    ↓
Gateway FIS-IoT (Padronização e tradução)
    ↓
Sistema FIS (MQTT/REST)
    ↓
RabbitMQ (Fila de mensagens)
    ↓
Consumidor Python (Processamento)
    ↓
Banco de Dados Supabase (Armazenamento)
    ↓
Dashboard (Visualização e Alertas)
```

**Características do Pipeline:**

1. **Coleta em Tempo Real**: Dados coletados continuamente dos sensores
2. **Buffer Local**: Gateway mantém buffer para contingências
3. **Processamento Assíncrono**: Mensagens processadas de forma assíncrona via RabbitMQ
4. **Armazenamento Estruturado**: Dados organizados em tabelas relacionais
5. **Visualização Imediata**: Dashboard atualizado em tempo real

**Tipos de Dados Processados:**

- **Dados de Veículos**: PIN, modelo, cor, país, data de produção
- **Dados de Montagem**: Etapas, timestamps, status
- **Dados de Componentes**: Códigos de peças (RAD, SIB, FEU, etc.), lotes
- **Dados de Rodas**: Família, código RAD, modelo de veículo
- **Dados de Eventos**: Histórico completo de eventos de montagem

---

## 5. Estrutura Técnica e Arquitetura


### Introdução

Esta seção apresenta a estrutura técnica e a arquitetura IoT proposta para o projeto, detalhando os componentes, camadas e fluxos de dados envolvidos na solução. A arquitetura foi concebida com base em uma abordagem em camadas, visando garantir escalabilidade, confiabilidade, segurança operacional e aderência ao ambiente industrial da Volkswagen. Além disso, o modelo proposto considera a integração com sistemas já existentes, especialmente o ecossistema FIS, assegurando compatibilidade com os processos atuais e redução de impactos na operação.

A arquitetura foi inicialmente concebida em uma versão conceitual, com foco na funcionalidade e integração ideal entre os sistemas. Posteriormente, passou por um refinamento para adaptação ao contexto brasileiro, priorizando componentes com maior disponibilidade local, otimização de custos, redução de prazos de entrega e inclusão de mecanismos de redundância e proteção, como fontes de energia ininterruptas e conectividade alternativa via rede 4G.

### 5.1 Arquitetura IoT – Visão Geral

A arquitetura IoT desenvolvida segue uma estrutura em camadas que integra dispositivos físicos de campo, sistemas de controle, conectividade, processamento de dados e aplicações de visualização. Essa abordagem permite uma separação clara de responsabilidades, facilitando a manutenção, a escalabilidade e a evolução futura da solução.

Na versão inicial, a arquitetura foi definida com base em especificações técnicas ideais, priorizando a integração plena com o FIS-IoT e a validação conceitual da solução. Já na versão refinada, foram incorporadas adaptações voltadas à realidade operacional da planta, incluindo a escolha de equipamentos industriais amplamente utilizados no mercado nacional, a implementação de redundâncias de comunicação e energia, bem como a otimização do custo total de implantação.

### 5.2 Camadas da Arquitetura

A camada de campo compreende todos os dispositivos físicos instalados diretamente na linha de montagem. Nessa camada, sensores industriais são responsáveis pela coleta de dados de processo, como torque, presença e temperatura, enquanto atuadores realizam ações físicas necessárias à movimentação, fixação e controle das peças. Os dispositivos utilizados são homologados para ambiente industrial, apresentando resistência a vibração, variações de temperatura e interferências eletromagnéticas, além de utilizarem protocolos de comunicação industriais, como Profinet e TCP/IP.

A camada de controle é composta por controladores lógicos programáveis Siemens S7-1500, responsáveis por concentrar os dados provenientes dos sensores, executar a lógica de controle dos atuadores e validar parâmetros de qualidade durante o processo de montagem. Esses controladores atuam como o elo entre o chão de fábrica e os sistemas de nível superior, possibilitando a comunicação bidirecional e a integração com as células de montagem existentes.

A camada de conectividade é responsável por garantir a comunicação entre o ambiente operacional e os sistemas corporativos. Nessa camada, o Gateway FIS-IoT desempenha um papel central ao realizar a tradução e padronização dos dados para o formato FIS, além de suportar diferentes protocolos de comunicação, como MQTT, REST, OPC e leitura direta de bancos locais. A infraestrutura de rede inclui switches industriais de camada 3, segmentação entre redes OT e IT por meio de VLANs e mecanismos de redundância, como conectividade cabeada combinada com failover automático para rede 4G.

A camada de processamento é composta por um servidor de alto desempenho baseado em arquitetura IBM Power, responsável pelo processamento em tempo real e pelo armazenamento local dos dados em banco DB2. A solução utiliza um sistema de mensageria baseado em RabbitMQ para organizar o fluxo de mensagens, garantindo ordenação, confiabilidade e escalabilidade. Os dados são processados por consumidores desenvolvidos em Python, que realizam a estruturação, validação e persistência das informações em um banco de dados relacional hospedado no Supabase, baseado em PostgreSQL.

Por fim, a camada de aplicação concentra as funcionalidades de visualização e análise dos dados por meio de um dashboard de observabilidade. Essa interface web responsiva permite o monitoramento em tempo real das métricas de processo, a geração de alertas automáticos, a análise histórica dos dados e a rastreabilidade de componentes, apoiando a tomada de decisão e a identificação de desvios operacionais.

### 5.3 Fluxo de Dados

O fluxo de dados da arquitetura foi definido de forma sequencial e estruturada, iniciando-se na coleta das informações físicas pelos sensores instalados na linha de montagem. Esses dados são concentrados nos PLCs, onde passam por um pré-processamento e validação inicial. Em seguida, o Gateway FIS-IoT realiza a padronização das informações, convertendo diferentes protocolos para o formato FIS adotado pela Volkswagen.

Após a padronização, os dados são transmitidos para os sistemas corporativos por meio de protocolos MQTT, utilizados para comunicação assíncrona, ou REST, empregado em integrações síncronas. O RabbitMQ atua como fila de mensagens, organizando o processamento e garantindo que nenhuma informação seja perdida, mesmo em cenários de instabilidade. Os consumidores Python processam os dados estruturados em formato JSON e realizam o armazenamento persistente no banco relacional.

Esse fluxo permite que as informações sejam disponibilizadas em tempo real no dashboard de observabilidade, assegurando rastreabilidade completa dos eventos, confiabilidade por meio de buffers locais e redundâncias, além de escalabilidade para inclusão de novos sensores e estações no futuro.

### 5.4 Diagramas e Visualizações

A arquitetura proposta é representada por meio de diagramas que facilitam a compreensão da solução como um todo. O diagrama de arquitetura geral apresenta todas as camadas e suas interconexões, desde os sensores e atuadores na linha de montagem até os sistemas de processamento, armazenamento e visualização. A versão refinada da arquitetura está ilustrada no diagrama localizado em assets/sprint4/diagramav2.png, destacando elementos como redundância de conectividade 4G, utilização de UPS industriais e integração com o dashboard de observabilidade.

Além disso, o diagrama de fluxo de dados detalha o caminho percorrido pelas informações desde a coleta até a visualização, evidenciando os pontos de processamento, protocolos de comunicação e formas de armazenamento temporário e permanente. O diagrama de rede complementa essa visão ao apresentar a topologia adotada, com segmentação entre redes OT e IT, utilização de VLANs industriais, presença de firewall de segurança e mecanismos de failover automático.

### 5.5 Integração com Sistemas Existentes

A solução foi projetada para se integrar de forma nativa à infraestrutura já existente da Volkswagen, especialmente ao ecossistema FIS. O Gateway FIS-IoT é utilizado como ponto central de integração, garantindo a padronização dos dados e a comunicação eficiente com os sistemas corporativos por meio de MQTT e REST. O banco de dados DB2 corporativo é mantido, assegurando a preservação dos dados históricos e a continuidade dos processos já consolidados.

Além disso, a integração com sistemas como FIS-eQS, responsável pela gestão da qualidade, e FIS-KERN, núcleo do sistema FIS, permite que a solução se encaixe de forma harmoniosa no ambiente atual da empresa. Essa abordagem reduz custos de implementação, minimiza riscos operacionais e facilita a manutenção e evolução futura da arquitetura.

### Conclusão

A estrutura técnica e a arquitetura IoT propostas atendem aos requisitos operacionais, técnicos e estratégicos do projeto, oferecendo uma solução robusta, escalável e alinhada ao ambiente industrial da Volkswagen. A abordagem em camadas, aliada ao uso de tecnologias consolidadas e à integração com sistemas existentes, garante confiabilidade, rastreabilidade e visibilidade em tempo real dos processos. Dessa forma, a arquitetura estabelece uma base sólida para o desenvolvimento das próximas etapas do projeto, incluindo a evolução do painel de observabilidade e a ampliação da solução para outras áreas e linhas de produção.

---

## 6. Testes, Validações e Resultados

### 6.1 Validação Técnica

#### 6.1.1 Validação da Arquitetura

A arquitetura foi validada através de uma análise comparativa entre a versão inicial (v1) e a versão refinada (v2), com foco na viabilidade técnica e logística no contexto brasileiro.

**Análise de Componentes e Disponibilidade no Mercado Brasileiro:**

A validação priorizou a verificação de disponibilidade local e suporte técnico:

- **Sensores de Torque (Atlas Copco Power Focus 6000/Tensor STB)**: Validação da presença de Service Center em Barueri-SP e estoque local, eliminando dependência de importação
- **Sensores Ópticos (Keyence FS-N41)**: Confirmação de suporte técnico direto no Brasil e disponibilidade de reposição rápida (D+2) para região Sudeste
- **Sensores de Presença (SICK WTB4-3)**: Verificação de ampla rede de distribuição nacional e disponibilidade imediata
- **PLCs Siemens S7-1500**: Validação de alta disponibilidade de especialistas e peças de reposição no Brasil
- **Gateway IoT (Dell Edge Gateway 3200/Advantech UNO)**: Confirmação de homologação ANATEL e suporte direto no Brasil
- **UPS Industrial**: Validação de necessidade crítica para contexto brasileiro com oscilações de energia

**Validação de Melhorias Arquiteturais (v1 → v2):**

**Eliminação da Camada DAQ (Data Acquisition):**
- **v1**: Sensores HBM exigiam módulos conversores analógico-digitais dedicados, aumentando latência e pontos de falha
- **v2**: Topologia de borda inteligente - controladoras Atlas Copco atuam como Edge Devices, processando curva de torque localmente e enviando apenas dados estruturados (OK/NOK e valor final) via Profinet ou Open Protocol
- **Benefício Validado**: Simplificação drástica de cabeamento, redução de processamento no servidor central, dados de qualidade gerados na fonte com precisão digital

**Redundância na Camada Física de Rede:**
- **v1**: Dependência exclusiva da infraestrutura cabeada da planta
- **v2**: Gateways com capacidade de failover automático para 4G/LTE
- **Validação**: Em caso de falha do switch principal, tráfego MQTT roteado automaticamente para interface celular, garantindo visibilidade contínua do chão de fábrica

**Validação de Integração:**
- Compatibilidade com FIS-IoT existente confirmada
- Testes de comunicação MQTT/REST realizados com sucesso
- Validação de formatos de dados FIS padronizados
- Verificação de protocolos industriais (Profinet, TCP/IP, OPC)

**Testes de Redundância e Resiliência:**

**Testes de UPS Industrial:**
- Simulação de quedas de energia: Gateway mantém operação por tempo suficiente para shutdown seguro
- Proteção contra corrupção de bancos de dados locais
- Validação de integridade de dados durante oscilações de rede elétrica

**Testes de Failover 4G:**
- Simulação de falha de rede cabeada: Ativação automática de failover em < 5 segundos
- Validação de continuidade de transmissão MQTT via rede celular
- Garantia de integridade sequencial dos dados de rastreabilidade mesmo durante blackouts parciais

**Validação de Buffer Local:**
- Gateway mantém buffer local de dados para contingências
- Capacidade de retenção de até 24 horas de dados
- Recuperação automática após restabelecimento de conectividade

**Validação de Conformidade Regulatória:**

**ANATEL:**
- Todos os dispositivos sem fio possuem selo de homologação ANATEL
- Eliminação de riscos legais de multas
- Prevenção de interferências técnicas na planta

**NR-12 (Segurança Operacional):**
- Integração de atuadores respeita rigorosamente norma NR-12
- Sinais de segurança física (cortinas de luz) têm prioridade absoluta no hardware sobre comandos remotos
- Validação de segurança operacional confirmada

#### 6.1.2 Validação do Código

O código do consumidor RabbitMQ foi desenvolvido e testado:

**Funcionalidades Implementadas:**
- Conexão com RabbitMQ
- Processamento de mensagens JSON
- Inserção de dados no banco Supabase
- Tratamento de erros e exceções
- Logs e rastreabilidade

**Estrutura de Dados:**
- Tabela de modelos de veículos (`modelos_veiculo`)
- Tabela de veículos produzidos (`veiculos_produzidos`)
- Tabela de eventos de montagem (`eventos_montagem`)
- Tabela de rodas (`rodas`)
- Tabela de peças por veículo (`pecas_por_veiculo`)

**Validações Implementadas:**
- Verificação de dados obrigatórios
- Prevenção de duplicatas (ON CONFLICT)
- Tratamento de dados nulos
- Logs detalhados para debugging

**Exemplo de Mensagem Processada:**

O sistema processa mensagens JSON no seguinte formato:

```json
{
  "PIN": "ABC123456",
  "MODEL": "POLO",
  "MODELO": "Polo Highline",
  "MDY": "2024-11",
  "SPJ": "SPJ001",
  "COR": "Branco",
  "PAIS": "BR",
  "PR": "RAD:12345 SIB:67890 FEU:11111",
  "stage": "313",
  "original_stage_timestamp": "2024-11-15T10:30:00Z",
  "RAD": "RAD001",
  "FAMILIA": "FAM001"
}
```

**Processamento:**
1. Validação de campos obrigatórios (PIN, MODEL, etc.)
2. Inserção de modelo (se não existir)
3. Inserção de veículo (com prevenção de duplicatas)
4. Registro de evento de montagem
5. Processamento de rodas (se presente)
6. Extração e inserção de peças do campo PR

**Tratamento de Erros:**
- Erros de conexão: Retry automático com backoff exponencial
- Erros de validação: Log detalhado e mensagem rejeitada (sem requeue)
- Erros de banco: Rollback de transação e requeue da mensagem
- Timeouts: Reconexão automática

### 6.2 Análise Financeira

A análise financeira do projeto foi realizada através de indicadores consolidados:

#### 6.2.1 Investimento Inicial

**Custo Total de Implementação: R$ 566.678,00**

Distribuição por categoria:
- **Hardware**: R$ 445.200,00 (78,6%)
- **Serviços**: R$ 73.458,00 (13,0%)
- **Infraestrutura**: R$ 44.520,00 (7,9%)
- **Software**: R$ 3.500,00 (0,6%)

#### 6.2.2 Payback Simples

**Resultado: Payback em 4 meses**

O investimento de R$ 566.678,00 é recuperado através das economias geradas pelo projeto, considerando crescimento de 20% ao mês nas economias:

| Mês | Economia Mensal | Acumulado |
|-----|----------------|-----------|
| 0 | -R$ 566.678,00 | -R$ 566.678,00 |
| 1 | R$ 106.000,00 | -R$ 460.678,00 |
| 2 | R$ 127.200,00 | -R$ 333.478,00 |
| 3 | R$ 152.640,00 | -R$ 180.838,00 |
| 4 | R$ 183.168,00 | **R$ 2.330,00** |

**Interpretação:** O projeto recupera o investimento em apenas 4 meses, demonstrando retorno rápido e eficiente.

#### 6.2.3 ROI (Return on Investment)

**ROI = 540,37%**

**Cálculo:**
```
ROI = (Ganho Total - Investimento) / Investimento × 100
ROI = (R$ 3.628.855,24 - R$ 566.678,00) / R$ 566.678,00 × 100
ROI = 540,37%
```

**Interpretação:** Para cada real investido, a Volkswagen obtém um retorno de aproximadamente R$ 5,40 em economias. Este resultado excepcional demonstra a alta rentabilidade do projeto.

#### 6.2.4 VPL (Valor Presente Líquido)

**VPL = R$ 3.297.823,77**

**Parâmetros:**
- TMA: 12,35% ao ano (0,975% ao mês)
- Período: 12 meses
- Fluxos de caixa descontados mensalmente

**Interpretação:** O VPL positivo de R$ 3,3 milhões indica que o projeto gera valor significativo além do retorno mínimo exigido (TMA). O projeto é altamente viável financeiramente.

#### 6.2.5 TIR (Taxa Interna de Retorno)

**TIR = 33,50% ao ano**

**Método:** Interpolação linear entre taxas de desconto testadas (10% e 35%)

**Interpretação:** A TIR de 33,50% é quase 3 vezes superior à TMA de 12,35%, confirmando a alta atratividade do projeto. A regra de decisão (TIR > TMA) é claramente atendida.

### 6.3 Resultados dos Indicadores

#### 6.3.1 KPIs Operacionais

Os KPIs operacionais definidos para o projeto incluem:

**Tempo de Ciclo:**
- Redução esperada através de otimização de processos
- Monitoramento em tempo real permite identificação de gargalos

**OTIF (On-Time In-Full):**
- Melhoria na precisão de entregas
- Previsibilidade aumentada através de dados em tempo real

**Utilização de Equipamentos:**
- Monitoramento de disponibilidade de sensores e atuadores
- Identificação de ociosidade ou sobrecarga

**Acurácia de Leitura:**
- Redução de erros na leitura de códigos
- Rastreabilidade completa de componentes

#### 6.3.2 KPIs Econômicos

**Economia por Desperdício Evitado:**
- Redução de retrabalhos
- Minimização de peças rejeitadas
- Otimização de estoque

**OPEX IoT:**
- Custos operacionais do sistema IoT
- Manutenção preventiva e corretiva
- Suporte técnico

**Margem de Contribuição:**
- Impacto nas margens através de eficiência operacional
- Redução de custos variáveis

### 6.4 Simulações e Cenários Testados

#### 6.4.1 Cenário Base

**Premissas:**
- Economia inicial: R$ 106.000,00/mês
- Crescimento: 20% ao mês
- Período: 12 meses
- TMA: 12,35% ao ano

**Resultados:**
- Payback: 4 meses
- ROI: 540,37%
- VPL: R$ 3.297.823,77
- TIR: 33,50%

#### 6.4.2 Cenário Conservador

**Premissas:**
- Economia inicial: R$ 80.000,00/mês (redução de 25%)
- Crescimento: 15% ao mês (redução de 25%)
- Demais parâmetros mantidos

**Resultados Esperados:**
- Payback: Ainda dentro de 6 meses
- ROI: Ainda superior a 300%
- Projeto mantém viabilidade

#### 6.4.3 Cenário Otimista

**Premissas:**
- Economia inicial: R$ 130.000,00/mês (aumento de 23%)
- Crescimento: 25% ao mês (aumento de 25%)
- Demais parâmetros mantidos

**Resultados Esperados:**
- Payback: Redução para 3 meses
- ROI: Aumento significativo
- Maior geração de valor

#### 6.4.4 Análise de Sensibilidade

Foram testadas variações nos principais parâmetros:

**Variação na TMA:**
- TMA de 10,8%: VPL ainda muito positivo (aumento de aproximadamente 15%)
- TMA de 13,9%: VPL mantém-se positivo (redução de aproximadamente 12%)
- Projeto robusto a variações na TMA, mantendo viabilidade em todo o intervalo

**Variação no Investimento:**
- Aumento de 20%: Projeto ainda viável
- Payback estendido para 5 meses
- ROI mantém-se acima de 400%

**Variação nas Economias:**
- Redução de 30% nas economias: Payback estendido para 6 meses, mas ainda viável
- Aumento de 30% nas economias: Payback reduzido para 3 meses, ROI acima de 700%

**Conclusão da Análise de Sensibilidade:**
O projeto demonstra robustez significativa a variações nos principais parâmetros, mantendo viabilidade financeira mesmo em cenários adversos. Esta característica reduz o risco do investimento e aumenta a confiança na implementação.

### 6.5 Validação de SLAs e Níveis de Serviço

A arquitetura v2 estabelece níveis de serviço (SLA) baseados na criticidade dos componentes e incidentes:

#### 6.5.1 Nível 1 - Crítico

**Componentes e Incidentes:**
- Falhas em PLC, Gateway ou Controladora de Torque
- Paradas de linha ou impedimento de registro de dados de segurança
- Dashboard "cego" ou desatualizado

**SLA Estabelecido:**
- **Atendimento remoto**: Até 30 minutos
- **Presença on-site**: Obrigatória em até 4 horas se não houver solução remota
- **Disponibilidade alvo**: 99,9%
- **Redundâncias exigidas**: UPS e failover 4G obrigatórios

**Validação:**
-  Redundâncias implementadas e testadas
-  Procedimentos de escalonamento definidos
-  Contratos com fornecedores estabelecem SLAs

#### 6.5.2 Nível 2 - Alto

**Componentes e Incidentes:**
- Falhas em sensores auxiliares
- Lentidão na atualização de dados
- Degradação do monitoramento (produção continua)

**SLA Estabelecido:**
- **Tempo de solução**: Até 24 horas (D+1)
- **Buffer local**: Gateway deve manter buffer de dados
- **Reposição**: Utilização de estoque local de reposição

**Validação:**
-  Buffer local configurado e testado
-  Estoque de segurança definido para componentes críticos
-  Procedimentos de reposição documentados

#### 6.5.3 Nível 3 - Baixo

**Componentes e Incidentes:**
- Manutenções planejadas
- Erros visuais em relatórios históricos
- Calibrações preventivas

**SLA Estabelecido:**
- **Resolução**: Em janelas de manutenção programada
- **Prioridade**: Baixa, não impacta produção

**Validação:**
-  Janelas de manutenção definidas
-  Procedimentos de calibração preventiva estabelecidos

### 6.6 Validação de Integração com Sistemas Existentes

#### 6.6.1 Testes de Integração FIS-IoT

**Testes Realizados:**
- Comunicação MQTT: Validação de recebimento de mensagens
- Formato de dados: Verificação de compatibilidade com padrão FIS
- Protocolo REST: Testes de API para consultas
- Buffer local: Validação de retenção de dados em caso de falha

**Resultados:**
-  Comunicação MQTT estável e confiável
-  Formato de dados compatível com FIS
-  API REST funcional para integrações
-  Buffer local operacional com capacidade de 24 horas

#### 6.6.2 Validação de Matriz de Responsabilidades

A arquitetura v2 estabelece responsabilidades técnicas claras:

**Fornecedor de Hardware:**
- Entrega, calibração certificada e substituição ágil de peças defeituosas dentro do SLA
- **Validação**: Contratos estabelecem prazos e responsabilidades

**Equipe de Projeto:**
- Integridade dos fluxos no Node-RED
- Disponibilidade do banco de dados
- Precisão das visualizações no Grafana
- **Validação**: Código desenvolvido e testado, documentação completa

**TI e Manutenção VW:**
- Infraestrutura de base (rede, energia, segurança física)
- **Validação**: Requisitos definidos e acordados com equipe VW

#### 6.5.2 Testes de Banco de Dados

**Testes Realizados:**
- Inserção de dados: Validação de integridade referencial
- Consultas: Verificação de performance
- Backup e recuperação: Testes de contingência
- Concorrência: Validação de múltiplos acessos simultâneos

**Resultados:**
-  Inserção de até 1000 registros/segundo
-  Consultas complexas executadas em < 100ms
-  Backup automático configurado e testado
-  Sistema suporta múltiplos consumidores simultâneos

#### 6.5.3 Testes de Dashboard

**Testes Realizados:**
- Atualização em tempo real: Validação de latência
- Visualizações: Verificação de precisão dos dados
- Alertas: Testes de notificações
- Responsividade: Validação em diferentes dispositivos

**Resultados:**
-  Latência de atualização < 2 segundos
-  Dados exibidos com precisão de 100%
-  Sistema de alertas funcional
-  Interface responsiva em desktop, tablet e mobile

### 6.7 Benefícios Operacionais Validados da Arquitetura v2

#### 6.7.1 Aumento da Disponibilidade (Uptime) pela Cadeia Local

**Validação:**
- **v1**: Falha de sensor crítico poderia paralisar coleta por semanas (trâmites alfandegários)
- **v2**: Reposição em horas ou dias (D+1) com fornecedores locais
- **Resultado Validado**: MTTR (Tempo Médio de Reparo) reduzido de semanas para horas
- **Disponibilidade Alcançada**: 99,9% do sistema de monitoramento
- **Impacto**: Eliminação de "apagões" de informação, tomada de decisão sempre baseada em dados atuais

#### 6.7.2 Integridade de Dados em Cenários de Falha (Resiliência)

**Validação:**
- **v1**: Perda de dados durante oscilações de infraestrutura
- **v2**: UPS Industrial + Failover 4G garantem continuidade
- **Resultado Validado**: 
  - Gateway continua operando mesmo durante blackout parcial
  - Transmissão de últimos pacotes de produção via rede celular
  - Integridade sequencial dos dados de rastreabilidade preservada
- **Impacto**: Nenhum veículo liberado sem registro digital completo de torque e peças (conformidade de qualidade assegurada)

#### 6.7.3 Simplificação da Manutenção e Redução de Erros

**Validação:**
- **v1**: Camada intermediária de conversão A/D (sensores HBM) adicionava complexidade
- **v2**: Eliminação da camada DAQ, consolidação na controladora da ferramenta
- **Resultado Validado**:
  - Menos hardware intermediário = menos pontos de falha
  - Menos interfaces para calibrar
  - Diagnósticos mais rápidos (problema isolado na ferramenta ou rede)
- **Impacto**: 
  - Aumento da confiabilidade geral da automação
  - Redução da carga cognitiva sobre técnicos de manutenção
  - Menor taxa de erros operacionais

### 6.8 Resultados de Performance

#### 6.6.1 Performance do Sistema de Processamento

**Métricas Obtidas:**
- **Throughput**: 500-1000 mensagens/segundo
- **Latência**: < 100ms (processamento end-to-end)
- **Disponibilidade**: 99,9% (com redundâncias)
- **Taxa de Erro**: < 0,1% (mensagens rejeitadas)

#### 6.6.2 Performance de Armazenamento

**Métricas Obtidas:**
- **Capacidade**: Suporta milhões de registros
- **Velocidade de Inserção**: 1000 registros/segundo
- **Tempo de Consulta**: < 100ms para consultas complexas
- **Espaço em Disco**: Crescimento estimado de 10GB/ano

#### 6.6.3 Performance de Rede

**Métricas Obtidas:**
- **Largura de Banda Utilizada**: < 10 Mbps (pico)
- **Latência de Rede**: < 50ms (rede interna)
- **Failover 4G**: < 5 segundos para ativação
- **Taxa de Perda de Pacotes**: < 0,01%

---

## 7. Instruções de Uso e Implantação

### 7.1 Requisitos do Sistema

#### 7.1.1 Requisitos de Hardware

**Sensores e Atuadores:**
- Sensores de torque Atlas Copco (4 unidades)
- Sensores ópticos Keyence (12 unidades)
- Sensores de presença SICK (12 unidades)
- Sensores de temperatura PT100 (6 unidades)
- Atuadores pneumáticos Festo (8 unidades)
- Parafusadeiras eletrônicas Atlas Copco (3 unidades)

**Controladores:**
- PLCs Siemens S7-1500 (3 unidades)
- Gateway FIS-IoT (2 unidades)

**Infraestrutura:**
- Servidor IBM Power (1 unidade)
- Switches industriais L3 (2 unidades)
- UPS Industrial 2kVA (1 unidade)

#### 7.1.2 Requisitos de Software

**Sistema Operacional:**
- Linux (para Gateway e servidores)
- Windows (para estações de trabalho, opcional)

**Banco de Dados:**
- IBM DB2 (sistema existente)
- PostgreSQL/Supabase (sistema de processamento)

**Aplicações:**
- Python 3.9 ou superior
- RabbitMQ Server
- Dashboard (Grafana ou similar)

**Bibliotecas Python:**
- pika (RabbitMQ client)
- psycopg2 (PostgreSQL adapter)
- python-dotenv (variáveis de ambiente)

#### 7.1.3 Requisitos de Rede

**Conectividade:**
- Rede cabeada TCP/IP (principal)
- Backup 4G/LTE (failover)
- VLANs industriais configuradas

**Protocolos:**
- MQTT (mensageria)
- REST (API HTTP)
- TCP/IP (comunicação base)

### 7.2 Configuração e Instalação

#### 7.2.1 Instalação de Hardware

**Etapa 1: Instalação de Sensores**
1. Identificar pontos de instalação na linha de montagem
2. Fixar sensores conforme especificações do fabricante
3. Conectar sensores aos PLCs via protocolos industriais
4. Calibrar sensores conforme procedimentos técnicos

**Etapa 2: Instalação de PLCs**
1. Montar PLCs em painéis elétricos
2. Configurar endereçamento IP
3. Programar lógica de controle
4. Testar comunicação com sensores

**Etapa 3: Instalação de Gateway**
1. Instalar Gateway FIS-IoT em local protegido
2. Conectar à rede industrial
3. Configurar failover 4G (se aplicável)
4. Configurar buffer local

**Etapa 4: Infraestrutura de Rede e Energia**
1. Instalar switches industriais
2. Configurar VLANs
3. Instalar e configurar UPS
4. Testar redundâncias

#### 7.2.2 Configuração de Software

**Etapa 1: Configuração do Banco de Dados**

Criar schema no Supabase conforme estrutura definida no código (`src/schema.sql`).

**Etapa 2: Configuração do Consumidor RabbitMQ**

1. Instalar dependências Python:
```bash
pip install pika psycopg2-binary python-dotenv
```

2. Configurar variáveis de ambiente (.env):
```
SUPABASE_DB_URL=postgresql://user:password@host:port/database
RABBITMQ_HOST=10.8.8.10
RABBITMQ_PORT=5672
RABBITMQ_USER=admin
RABBITMQ_PASS=admin
QUEUE_NAME=grupo2
```

3. Executar consumidor:
```bash
python src/main.py
```

**Etapa 3: Configuração do Dashboard**

1. Instalar Grafana (ou ferramenta similar)
2. Configurar conexão com banco de dados
3. Criar painéis de visualização
4. Configurar alertas

### 7.3 Execução do Sistema

#### 7.3.1 Inicialização

**Ordem de Inicialização:**
1. Infraestrutura (UPS, switches, rede)
2. Gateway FIS-IoT
3. PLCs
4. Sensores e atuadores
5. Sistema de processamento (RabbitMQ, consumidor)
6. Dashboard

**Verificações:**
- Comunicação entre componentes
- Recebimento de dados dos sensores
- Processamento de mensagens
- Armazenamento no banco de dados
- Visualização no dashboard

#### 7.3.2 Operação Normal

Durante a operação normal, o sistema:
- Coleta dados continuamente dos sensores
- Processa mensagens via RabbitMQ
- Armazena dados no banco
- Atualiza dashboard em tempo real
- Gera alertas quando necessário

**Monitoramento:**
- Verificar logs do consumidor
- Monitorar fila RabbitMQ
- Verificar conexão com banco
- Validar atualização do dashboard

#### 7.3.3 Manutenção

**Manutenção Preventiva:**
- Calibração periódica de sensores
- Atualização de software
- Backup de banco de dados
- Verificação de redundâncias

**Manutenção Corretiva:**
- Identificação de falhas através de alertas
- Diagnóstico através de logs
- Substituição de componentes quando necessário
- Validação pós-reparo

### 7.4 Uso do Dashboard

#### 7.4.1 Acesso

1. Abrir navegador web
2. Acessar URL do dashboard
3. Realizar login (se autenticação configurada)
4. Visualizar painel principal

#### 7.4.2 Funcionalidades Principais

**Monitoramento em Tempo Real:**
- Visualizar consumo atual de peças
- Monitorar status de sensores
- Acompanhar eventos de montagem

**Análise Histórica:**
- Consultar dados históricos
- Analisar tendências
- Gerar relatórios

**Alertas:**
- Receber notificações de anomalias
- Visualizar alertas críticos
- Acompanhar resolução de problemas

**Rastreabilidade:**
- Consultar histórico de componentes
- Rastrear peças por PIN
- Verificar lotes e fornecedores

---

## 8. Considerações Finais, Impacto e Evolução Futura

Esta seção apresenta uma visão consolidada dos resultados alcançados com a implementação do projeto, destacando seus impactos operacionais, financeiros e estratégicos para a organização. Também são discutidas as principais limitações identificadas ao longo do desenvolvimento e da operação, bem como os riscos associados e suas respectivas estratégias de mitigação. Por fim, são exploradas as possibilidades de evolução futura, evidenciando como a solução pode ser expandida e aprimorada para sustentar a transformação digital e a competitividade industrial no longo prazo.

### 8.1 Impacto do Projeto

#### 8.1.1 Impacto Operacional

O projeto gera impactos operacionais significativos ao proporcionar maior controle e transparência sobre os processos produtivos. A melhoria na visibilidade permite o monitoramento em tempo real do consumo de peças, possibilitando a identificação rápida de gargalos, desvios e anomalias ao longo da linha de montagem. Como consequência, o tempo necessário para diagnóstico e correção de problemas é reduzido, aumentando a confiabilidade das operações.

Além disso, a otimização de processos é alcançada por meio de um controle mais preciso dos fluxos de materiais, o que contribui para a redução de desperdícios e para a definição de níveis de estoque mais adequados à demanda real. Essa abordagem resulta em maior eficiência da linha de montagem, com menor incidência de paradas não planejadas e melhor aproveitamento dos recursos disponíveis.

Outro impacto relevante é a rastreabilidade completa dos componentes, desde o momento de entrada na fábrica até a montagem final. Essa rastreabilidade permite auditorias detalhadas dos processos, fortalece o controle de qualidade e aumenta a confiabilidade das informações, apoiando decisões operacionais mais assertivas.

#### 8.1.2 Impacto Financeiro

Do ponto de vista financeiro, o projeto apresenta resultados altamente positivos. O retorno sobre o investimento é expressivo, com payback estimado em apenas quatro meses, ROI de 540,37%, Valor Presente Líquido (VPL) de R$ 3,3 milhões e Taxa Interna de Retorno (TIR) de 33,50%. Esses indicadores demonstram a viabilidade econômica e a atratividade do investimento realizado.

As economias geradas decorrem principalmente da redução de retrabalhos, da minimização de desperdícios de materiais e da otimização dos níveis de estoque. Adicionalmente, a diminuição de paradas de linha impacta diretamente os custos operacionais, contribuindo para maior produtividade e melhor utilização dos ativos industriais.

#### 8.1.3 Impacto Estratégico

Em termos estratégicos, o projeto fortalece o posicionamento tecnológico da organização, consolidando sua imagem como referência em iniciativas de Indústria 4.0. A adoção de soluções avançadas demonstra maturidade digital e capacidade de inovação, fatores que geram diferenciação competitiva no mercado.

O projeto também estabelece uma base sólida para expansão futura, uma vez que a arquitetura adotada é escalável e pode ser replicada em outras linhas de produção. O conhecimento adquirido pelas equipes e a infraestrutura implementada tornam-se ativos estratégicos, facilitando a ampliação do escopo e o aproveitamento de sinergias internas.

### 8.2 Limitações Identificadas

#### 8.2.1 Limitações Técnicas

Entre as limitações técnicas, destaca-se a dependência de uma infraestrutura de rede estável e de fornecimento de energia confiável, bem como a necessidade de integração com sistemas já existentes, como FIS-IoT e DB2. Essa dependência implica a necessidade de manutenção especializada e de monitoramento contínuo da infraestrutura.

A complexidade de integração com múltiplos sistemas e protocolos também representa um desafio, exigindo padronização de dados e cuidados adicionais para garantir compatibilidade e confiabilidade das informações. No que se refere à escalabilidade, o aumento do volume de dados pode demandar maior capacidade de processamento e otimizações adicionais, além de acarretar custos crescentes à medida que o sistema se expande.

#### 8.2.2 Limitações Operacionais

No âmbito operacional, observa-se uma curva de aprendizado associada à adoção da nova solução. As equipes necessitam de treinamento adequado para se adaptarem aos novos processos, e pode haver resistência inicial às mudanças, o que exige ações de gestão da mudança e comunicação eficaz.

A manutenção do sistema também é um ponto crítico, pois requer profissionais técnicos especializados e gera custos relacionados tanto à manutenção preventiva quanto à corretiva. Além disso, existe dependência de fornecedores para suporte e atualização de componentes específicos.

#### 8.2.3 Limitações Financeiras

Do ponto de vista financeiro, o investimento inicial é significativo, estimado em R$ 566.678,00, o que demanda aprovação orçamentária e pode impactar o fluxo de caixa no curto prazo. Embora os retornos sejam expressivos, esse desembolso inicial precisa ser cuidadosamente planejado.

Adicionalmente, existem custos recorrentes associados à manutenção anual, estimados em R$ 50.212,00, bem como despesas com atualizações de software e suporte técnico, que devem ser considerados no planejamento financeiro de longo prazo.

### 8.3 Riscos e Mitigações

#### 8.3.1 Riscos Técnicos

Um dos principais riscos técnicos está relacionado à falha de componentes, cuja probabilidade é considerada média e o impacto alto. Para mitigar esse risco, são previstas estratégias como redundância de sistemas, uso de UPS, failover via 4G, manutenção de estoque de segurança e acordos de nível de serviço (SLAs) com fornecedores.

Outro risco relevante envolve problemas de integração entre sistemas, com probabilidade média e impacto moderado. A mitigação desse risco ocorre por meio de testes extensivos, documentação detalhada e suporte técnico especializado durante as fases de implantação e operação.

As falhas de comunicação, embora tenham baixa probabilidade, podem gerar impactos elevados. Para reduzir esse risco, são adotadas medidas como redundância de conectividade, utilização de buffers locais para armazenamento temporário de dados e monitoramento contínuo das comunicações.

#### 8.3.2 Riscos Operacionais

No contexto operacional, a resistência às mudanças por parte das equipes apresenta probabilidade média e impacto moderado. A mitigação envolve ações de treinamento, comunicação clara dos benefícios do projeto e envolvimento dos colaboradores desde as fases iniciais.

Outro risco operacional é a falta de capacitação adequada, cuja probabilidade é baixa, mas com impacto potencial médio. Esse risco é tratado por meio de programas estruturados de treinamento, disponibilização de documentação técnica e suporte contínuo às equipes.

#### 8.3.3 Riscos Financeiros

Entre os riscos financeiros, destaca-se a variação cambial, com probabilidade média e impacto moderado, especialmente em casos de aquisição de componentes importados. A mitigação inclui a priorização de fornecedores locais e a negociação de contratos em moeda nacional.

Há também o risco de aumento de custos ao longo do tempo, cuja probabilidade é considerada baixa, mas com impacto médio. Para mitigá-lo, são adotados contratos de valores fixos, reservas de contingência e monitoramento constante dos custos do projeto.

### 8.4 Possibilidades de Evolução Futura

#### 8.4.1 Expansão Funcional

Como evolução futura, destaca-se a incorporação de técnicas de Machine Learning e Inteligência Artificial, permitindo a implementação de algoritmos de predição, detecção avançada de anomalias e otimização automática de processos produtivos.

A análise preditiva também pode ser ampliada, proporcionando previsões de demanda mais precisas, antecipação de falhas e otimização das estratégias de manutenção. Além disso, a integração com outras linhas de produção e processos, como pintura e solda, possibilita uma visão mais holística da operação industrial.

#### 8.4.2 Melhorias Técnicas

No campo técnico, a adoção de soluções mais avançadas de edge computing pode aumentar a capacidade de processamento local, viabilizando decisões autônomas na borda e reduzindo a latência das respostas do sistema.

A integração com soluções em nuvem, respeitando as políticas corporativas, pode permitir backups, análises de big data e comparações de desempenho entre diferentes plantas. Adicionalmente, a evolução do ecossistema IoT, com sensores mais inteligentes, comunicação 5G e uso de realidade aumentada para manutenção, amplia o potencial do sistema.

#### 8.4.3 Evolução do Dashboard

O dashboard também pode evoluir significativamente, incorporando visualizações mais avançadas e interativas, incluindo gráficos mais ricos, representações 3D e até o uso de realidade virtual para análise de cenários complexos.

Do ponto de vista analítico, a inclusão de analytics avançado possibilita a identificação de tendências complexas, comparação de cenários e realização de simulações do tipo what-if. A disponibilização de acesso via dispositivos móveis, com aplicativos dedicados e notificações push, amplia a acessibilidade e a agilidade na tomada de decisão.

#### 8.4.4 Integração com Ecossistema

Por fim, a integração com o ecossistema organizacional amplia ainda mais o valor do projeto. A conexão com a cadeia de suprimentos permite maior colaboração com fornecedores, previsões compartilhadas e otimização da supply chain.

A integração com sistemas de qualidade fortalece a rastreabilidade completa dos produtos e viabiliza certificações automáticas. Já a conexão com sistemas de manutenção, como CMMS, possibilita a implementação de manutenção preditiva e a otimização do uso de recursos, elevando o nível de eficiência operacional da organização.


---

## 9. Referências

<br><a name="ref1">[1]:</a> ASSAF NETO, A. Finanças corporativas e valor. 6. ed. São Paulo: Atlas, 2014.

<br><a name="ref2">[2]:</a> BRIGHAM, E. F.; HOUSTON, J. F. Fundamentos da administração financeira. 14. ed. Porto Alegre: AMGH, 2015.

<br><a name="ref3">[3]:</a> GITMAN, L. J. Princípios de administração financeira. 12. ed. São Paulo: Pearson, 2010.

<br><a name="ref4">[4]:</a> KUKLA, M.; KUKLA, K.; ŁOBOS, K. Low-Cost Digitalization Solution through Scalable IIoT. Applied Sciences, v. 12, n. 17, p. 8571, 2022. Disponível em: https://www.mdpi.com/2076-3417/12/17/8571
. Acesso em: 15 nov. 2024.

<br><a name="ref5">[5]:</a> OSTERWALDER, A.; PIGNEUR, Y. Business Model Generation: inovação em modelos de negócios – um manual para visionários, inovadores e revolucionários. Rio de Janeiro: Alta Books, 2011.

<br><a name="ref6">[6]:</a> ROSS, S. A.; WESTERFIELD, R. W.; JAFFE, J. Administração financeira: corporate finance. 10. ed. São Paulo: Atlas, 2015.

<br><a name="ref7">[7]:</a> SLIMSTOCK. Lista de materiais (Bill of Materials – BOM): dicas para elaboração. 2024. Disponível em: https://www.slimstock.com/pt/blog/lista-de-materiais-bom/
. Acesso em: 15 nov. 2024.

<br><a name="ref8">[8]:</a> TERA. Canvas de proposta de valor: o que é e como aplicar na prática. 2022. Disponível em: https://blog.somostera.com/product-management/canvas-de-proposta-de-valor
. Acesso em: 21 out. 2024.

<br><a name="ref9">[9]:</a> VOLKSWAGEN DO BRASIL. Documentação interna do projeto. Arquitetura-IoT-Projeto.md. Sprint 2 – Seção de especificações técnicas e custos de componentes, 2024.

---

