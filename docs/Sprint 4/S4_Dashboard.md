# Sprint 4 - Dashboard - Versão 01

## 1.1 Introdução

A indústria de manufatura moderna enfrenta desafios relacionados a eficiência, qualidade e competitividade global. Nesse contexto, dashboards estão se tornando cada vez mais ferramentas essenciais para transformar dados complexos em informações visuais claras. Eles permitem que gestores e operadores acompanhem em tempo real o desempenho da linha de produção, identifiquem falhas e tomem decisões rápidas e fundamentadas.A adoção de dashboards possibilita tomadas de decisão baseadas em dados, otimizando processos e garantindo maior controle sobre a qualidade.Este documento mostra a primeira versão feito pelo nosso grupo, do dashboard desenvolvido para monitorar a linha. A estrutura foi organizada em seções que refletem os principais aspectos do processo produtivo. Cada seção fala de indicadores específicos que ajudam entender melhor do geral do detalhamento operacional.

## 1.2. Visão Geral

A seção **Visão Geral** apresenta os principais indicadores operacionais da linha de montagem, permitindo o acompanhamento em tempo real da produção, da qualidade das peças instaladas e do status dos veículos.  
A estrutura foi pensada para oferecer uma leitura rápida e integrada do desempenho da fábrica, com foco em produtividade, estabilidade e alertas críticos.

![image](https://res.cloudinary.com/dpks4ergy/image/upload/v1764978627/Captura_de_Tela_2025-12-05_%C3%A0s_20.50.09_nfhtuh.png)


### 1.2.1 Conexão com Wireframes e User Stories

A seção Visão Geral implementa os elementos previstos no planejamento inicial, com foco em indicadores de produção, qualidade e status operacional.

| Elemento do Wireframe     | Implementação no Dashboard        |
|---------------------------|----------------------------------|
| Produção por hora         | Gráfico “Produção por hora”      |
| Status de veículos        | Gráfico “Finalizado x Em produção” |
| Qualidade geral           | Indicador “Peças corretas”       |
| Alertas operacionais      | Painel “Alertas”                 |
| Distribuição por modelo   | Tabela “Produção por modelo”     |
| Atividade por estação     | Tabela “Linha de Montagem”       |

Então seguimos como referencia o wireframe, e adaptamos para deixar ele de forma visual mais limpa e de facíl entendimento.

**User Stories atendidas:**

| User Story                        | Como foi atendida                                      |
|----------------------------------|--------------------------------------------------------|
| US1 – Visualização em tempo real | Indicadores atualizados com base nos eventos IoT       |
| US2 – Detecção de falhas         | KPI de peças corretas e alertas evidenciam anomalias   |
| US3 – Acompanhamento da produção | Gráficos de produção por hora e por modelo             |
| US4 – Consulta de status         | Tabelas mostram distribuição por estação e modelo      |

### 1.2.2 Organização da Seção e Lógica de Leitura

A seção foi organizada em três blocos: **produção, qualidade e status**.

### Produção
- **Produção por hora:** mostra o ritmo de produção ao longo do dia, permitindo identificar picos e quedas.  
- **Produção por modelo:** detalha os volumes por tipo de carro, útil para controle de produção.  
- **Linha de Montagem:** apresenta a quantidade de veículos processados por cada etapa da estação.  

### Qualidade
- **Peças corretas:** mostra a taxa de acerto na instalação de componentes, sendo um termômetro da qualidade geral.  

### Status
- **Finalizado x Em produção:** mostra a proporção de veículos concluídos versus em andamento.  
- **Alertas:** destaca ocorrências críticas que exigem atenção imediata.  

A Visão Geral permite uma leitura rápida do estado atual da fábrica, integrando produção, qualidade e status em uma única tela.

---
## 1.3. Linha de montagem

A seção **Linha de Montagem** apresenta os indicadores que vão ajudar no desempenho das estações e à eficiência do processo produtivo.  
Seu objetivo é identificar problemas, retrabalhos e comportamentos estranhos por modelo ou estação, permitindo ajustes operacionais e melhorias.

![image](https://res.cloudinary.com/dpks4ergy/image/upload/v1764978719/Captura_de_Tela_2025-12-05_%C3%A0s_20.51.48_qtcgyr.png)

## 1.3.1 Conexão com Wireframes e User Stories

A estrutura da seção foi baseada nos elementos previstos no wireframe, com foco em tempo de operação, retrabalho e distribuição por modelo.

| Elemento do Wireframe     | Implementação no Dashboard        |
|---------------------------|----------------------------------|
| KPI de retrabalho         | Gráfico “Índice de Retrabalho”   |
| Diagnóstico por modelo    | Gráfico “Modelo x Linha de Montagem” |
| Tempo por estação         | Gráfico “Tempo por Estação”      |
| Erros por modelo e linha  | Painel “Erro Modelo x Linha”     |

**User Stories atendidas:**

| User Story                        | Como foi atendida                                      |
|----------------------------------|--------------------------------------------------------|
| US1 – Visualização em tempo real | Gráficos atualizados com base nos eventos IoT          |
| US2 – Detecção de falhas         | Retrabalho e tempo por estação evidenciam anomalias    |
| US3 – Acompanhamento da operação | Distribuição por modelo e tempo por estação            |
| US4 – Diagnóstico detalhado      | Painéis permitem análise por modelo e estação          |

### 1.3.2 Organização da Seção e Lógica de Leitura

A seção foi dividida em dois blocos: **eficiência e diagnóstico**.

### Eficiência
- **Índice de Retrabalho:** mostra a quantidade de correções realizadas, sendo um alerta direto de falhas no processo.  
- **Tempo por Estação:** destaca estações com tempo acima do ideal, permitindo identificar problemas.  

### Diagnóstico
- **Modelo x Linha de Montagem:** mostra a distribuição dos modelos pelas estações, útil para entender o fluxo.  
- **Erro Modelo x Linha:** painel reservado para exibir erros específicos por modelo e estação.  

A seção permite uma leitura operacional da linha, com foco no desempenho e diagnóstico.

---
## 1.4. Peças 

A seção **Peças** apresenta os indicadores relacionados a qualidade dos componentes usados na montagem. O objetivo é identificar peças com alto índice de falha, acompanhar o consumo por período e mapear os setores mais críticos.

![image](https://res.cloudinary.com/dpks4ergy/image/upload/v1764978765/Captura_de_Tela_2025-12-05_%C3%A0s_20.52.31_nnmtiu.png)

## 1.4.1 Conexão com Wireframes e User Stories

A estrutura da seção foi baseada nos elementos previstos para controle de qualidade e rastreabilidade.

| Elemento do Wireframe     | Implementação no Dashboard             |
|---------------------------|---------------------------------------|
| KPI de peças erradas      | Indicador “Peças Erradas”             |
| Diagnóstico por peça      | Painél “Peças com maior índice de falha” |
| Consumo por período       | Gráfico “Consumo de Peças no Período” |
| Falhas por setor          | Gráfico “Setores x Falhas”            |

**User Stories atendidas:**

| User Story                        | Como foi atendida                                      |
|----------------------------------|--------------------------------------------------------|
| US1 – Visualização em tempo real | Indicadores atualizados com base nos eventos IoT       |
| US2 – Detecção de falhas         | Painél e gráfico por setor evidenciam peças críticas  |
| US3 – Acompanhamento da produção | Consumo por período mostra o volume processado         |
| US4 – Diagnóstico detalhado      | Painéis permitem análise por peça e setor              |

## 1.4.2 Organização da Seção e Lógica de Leitura

A seção foi dividida em dois blocos: **qualidade e consumo**.

### Qualidade
- **Peças Erradas:** mostra a quantidade e percentual de peças instaladas incorretamente.  
- **Peças com maior índice de falha:** painel que destaca os códigos de peças com maior volume de erros.  
- **Setores x Falhas:** mostra quais setores concentram os maiores volumes de falha.  

### Consumo
- **Consumo de Peças no Período:** mostra o volume de peças utilizadas por dia, permitindo avaliar o ritmo de produção.  

A seção permite uma leitura detalhada da qualidade dos componentes, com foco em rastreabilidade e melhoria contínua.

### 1.5 Rodas

A seção **Rodas** apresenta os indicadores utilizados para monitorar a qualidade da instalação de rodas na linha de montagem. Trata-se de um componente recorrente no processo produtivo e relevante para a segurança do veículo, o que exige acompanhamento contínuo de divergências entre o código esperado e o instalado, bem como do comportamento diário da produção.

O painel foi estruturado para possibilitar a identificação de falhas, padrões por tipo de peça e registros individuais que auxiliam na auditoria do processo.

<div align="center">
  <sub>Imagem 1: Visão Geral — Seção Rodas</sub><br>
  <img src="../../assets/sprint4/roda.png" width="100%" alt="Painel geral da seção rodas"><br>
  <sup>Autoria própria (2025)</sup>
</div>
<br><br>

#### 1.5.2 Conexão com Wireframes e User Stories

A organização da seção segue os elementos previstos no wireframe: um indicador principal, gráficos de distribuição, acompanhamento da produção e uma tabela de auditoria.

| Elemento do Wireframe | Implementação no Dashboard |
|----------------------|---------------------------|
| KPI de falha | Taxa de Falha das Rodas |
| Diagnóstico por categoria | Erro x Tipo de Roda |
| Indicador operacional | Produção Diária |
| Auditoria | Esperado x Instalado |

A implementação também atende às User Stories relacionadas ao monitoramento em tempo real, identificação de falhas, acompanhamento do ritmo produtivo e consulta a registros detalhados.

| User Story | Como foi atendida |
|------------|-------------------|
| **US1 – Visualização em tempo real** | Indicadores atualizados conforme novos eventos IoT são processados. |
| **US2 – Detecção de falhas** | O KPI e o gráfico por tipo evidenciam anomalias. |
| **US3 – Acompanhamento da produção** | A produção diária mostra o volume processado e sua variação. |
| **US4 – Auditoria detalhada** | A tabela exibe cada evento registrado com seus respectivos valores. |

#### 1.5.3 Organização da Seção e Lógica de Leitura

A seção foi dividida em duas camadas: **qualidade** e **produção/auditoria**. Essa organização facilita a interpretação dos dados e permite que o usuário avance da visão geral para o detalhamento conforme necessário.

**Indicadores Superiores de Qualidade**

<div align="center">
  <sub>Imagem 2: Indicadores de Qualidade</sub><br>
  <img src="../../assets/sprint4/roda1.png" width="100%" alt="Indicadores superiores das rodas"><br>
  <sup>Taxa de falha, erros por tipo e validação geral</sup>
</div>
<br><br>

**a) Taxa de Falha das Rodas**  
Indicador que sintetiza o percentual de divergências entre o código esperado e o código instalado.  
Variações nesse indicador sugerem necessidade de verificação do abastecimento, da leitura sensorial ou da operação da estação.

**b) Erro x Tipo de Roda**  
Gráfico que distribui os erros por tipo de roda, permitindo identificar padrões de falha associados a códigos específicos.  
Concentrações elevadas em um único tipo podem indicar lote inadequado, problemas de estoque ou inconsistências nas instruções de montagem.

**c) Validação Geral (OK x ERRADO)**  
Mostra o volume total de instalações corretas e incorretas no período.  
Complementa o KPI ao evidenciar a dimensão absoluta do retrabalho ou da estabilidade da etapa.

**Indicadores Inferiores de Produção e Auditoria**

<div align="center">
  <sub>Imagem 3: Indicadores de Produção e Auditoria</sub><br>
  <img src="../../assets/sprint4/roda2.png" width="100%" alt="Indicadores inferiores das rodas"><br>
  <sup>Produção diária e divergências registradas</sup>
</div>
<br><br>

**a) Produção Diária de Rodas**  
Apresenta o volume de rodas instaladas por dia.  
Permite observar regularidade, quedas na produção ou variações associadas ao fluxo de ingestão dos dados.

**b) Tabela “Esperado x Instalado”**  
Lista cada evento de instalação com seus respectivos atributos: PIN, categoria, código esperado, código recebido e status.  
Funciona como registro de auditoria, permitindo identificar ocorrências repetidas, padrões de falha e comportamentos específicos por tipo de roda.

A seção integra indicadores de qualidade, produtividade e auditoria, permitindo análise operacional completa da etapa de instalação de rodas. Sua organização favorece a interpretação progressiva dos dados, do panorama geral ao detalhamento. A estrutura mantida é consistente com o planejamento inicial e atende às necessidades descritas nas User Stories, contribuindo para maior controle do processo e suporte à tomada de decisão.

### 1.6 Bancos

A seção **Bancos** apresenta os indicadores utilizados para acompanhar a qualidade da instalação dos bancos automotivos, um dos subconjuntos de peças de maior impacto direto na segurança e ergonomia do veículo. Assim como na seção de Rodas, o painel monitora divergências entre o código esperado e o código recebido, porém com uma complexidade adicional: os bancos pertencem a categorias mais amplas (ex.: SIB, FEU), o que exige agrupamentos específicos e o uso de filtros para análise segmentada.

O painel foi estruturado para evidenciar o comportamento geral da etapa, destacar padrões de falha por categoria e registrar eventos individuais para auditoria.

<div align="center">
  <sub>Imagem 1: Visão Geral — Seção Bancos</sub><br>
  <img src="../../assets/sprint4/banco.png" width="100%" alt="Painel geral da seção bancos"><br>
  <sup>Autoria própria (2025)</sup>
</div>
<br><br>

#### 1.6.1 Conexão com Wireframes e User Stories

O planejamento de interface previa um conjunto de elementos que orientavam a estrutura desta seção: um indicador principal, gráficos de distribuição de erros, informações operacionais e uma tabela de auditoria. A implementação traduz esses elementos nos seguintes componentes:

| Elemento do Wireframe | Implementação no Dashboard |
|----------------------|---------------------------|
| KPI de falha | Taxa de Falha Geral dos Bancos |
| Diagnóstico por categoria | Erro por Categoria |
| Diagnóstico por item | Erro por Peça |
| Auditoria | Tabela de Instalações (Esperado x Recebido) |
| Tendência operacional | Tendência Diária da Qualidade dos Bancos |

Além disso, a seção atende às User Stories relacionadas ao monitoramento em tempo real, à identificação de falhas, ao acompanhamento da produção e à consulta de registros individuais:

| User Story | Atendimento |
|------------|-------------|
| **US1 – Visualização em tempo real** | Gráficos atualizados continuamente a partir dos eventos IoT processados. |
| **US2 – Detecção de falhas** | O KPI e os gráficos de erro destacam comportamentos inesperados. |
| **US3 – Acompanhamento da produção** | A tendência diária permite avaliar estabilidade e oscilações da etapa. |
| **US4 – Auditoria e rastreabilidade** | A tabela apresenta todos os registros com seus respectivos atributos. |

#### 1.6.2 Organização da Seção e Lógica de Leitura

**a) Taxa de Falha Geral dos Bancos**

Este indicador apresenta o percentual total de instalações incorretas no período selecionado. Trata-se do primeiro ponto de atenção, permitindo identificar se a etapa opera de forma consistente ou se há desvios que exigem investigação. Variações na taxa podem resultar de:

- abastecimento incorreto de peças,  
- falha na leitura de código,  
- lote inadequado,  
- desvios operacionais.

**b) Erro por Peça**

O gráfico exibe o volume de erros associados a uma peça específica, definida pela variável `${pr_banco}`. Esse mecanismo de filtragem permite ao usuário concentrar a análise em um componente selecionado, identificando se um determinado código apresenta comportamento anormal.

**c) Erro por Categoria**

Este painel apresenta o agrupamento de erros por macro-categoria (ex.: SIB, FEU). Ele é útil quando se deseja identificar se grupos inteiros de peças estão apresentando maior propensão a falhas, o que pode sugerir problemas de fornecedores, lotes ou características estruturais da categoria.

**d) Tabela de Eventos (Esperado x Recebido)**  

A tabela lista todos os eventos de instalação, contendo: PIN, código_pr, macro categoria, valor esperado, valor recebido e status.  
Ela funciona como a camada de auditoria da seção, permitindo observar registros individuais e identificar:

- repetições de erro em um mesmo PIN ou posto,  
- discrepâncias recorrentes por categoria,  
- eventos possivelmente associados a falhas de operação.

Ao conectar cada indicador à sua ocorrência concreta, a tabela encerra o ciclo analítico da seção.

**e) Tendência Diária da Qualidade dos Bancos**

O gráfico de tendência apresenta a evolução diária da etapa, permitindo avaliar:

- estabilidade da operação,  
- momentos de queda ou interrupção,  
- possíveis impactos de lotes, turnos ou mudanças operacionais.

Com ele, é possível contextualizar os erros observados nos demais indicadores ao longo do tempo.

#### 1.6.3 Uso de Filtros

A seção **Bancos** é a primeira do dashboard a incorporar **filtros dinâmicos**. Essas variáveis tornam a análise mais flexível, permitindo a seleção de:

| Variável | Finalidade |
|---------|-----------|
| `${model}` | Filtrar por modelo de veículo |
| `${stage}` | Filtrar por etapa da linha |
| `${pr_banco}` | Filtrar por categoria/código de banco |

Esse conjunto permite análises mais específicas, adequadas a diferentes cenários operacionais. Ao selecionar uma categoria, todos os gráficos da seção são recalculados, oferecendo ao usuário uma visão segmentada da etapa.

A seção **Bancos** consolida indicadores de falha, distribuição por categoria e peça, registros individuais e tendência temporal, oferecendo uma visão completa da etapa de instalação dos assentos. A presença de filtros torna a análise mais precisa, enquanto a estrutura do painel mantém consistência com o planejamento inicial e atende às User Stories propostas. Trata-se de um módulo que complementa os demais e contribui para o monitoramento contínuo da qualidade da montagem.

### 1.7. Alertas

A funcionalidade de alertas foi implementada para garantir o monitoramento contínuo da operação e possibilitar intervenção rápida diante de situações que indiquem risco, falha ou comportamento fora do esperado. Os alertas atuam como um complemento dos indicadores visuais presentes nos dashboards, fornecendo notificações automáticas quando determinados limites ou condições são atingidos.

O sistema de alertas do Grafana avalia periodicamente as regras configuradas e altera seu estado conforme os dados consultados no Supabase. Dessa forma, o usuário tem acesso não apenas ao estado atual da linha, mas também ao histórico completo de ocorrências, permitindo análises posteriores.

#### 1.7.1 Funcionamento Geral dos Alertas

Os alertas criados nesta sprint monitoram condições associadas à etapa de montagem e às peças instaladas. A lógica consiste em:

1. **Avaliar periodicamente** (a cada 1 minuto) as métricas selecionadas;  
2. **Comparar os valores obtidos** com os limiares configurados (thresholds);  
3. **Alterar o estado do alerta** para *Normal*, *Pending* ou *Alerting*;  
4. **Registrar o histórico completo** desses estados;  
5. **Enviar notificações** para o canal configurado no Grafana (e-mail).

Esse fluxo integra-se à proposta de acompanhamento em tempo real definida nas User Stories da sprint.

#### 1.7.2 Estados do Alerta

Os alertas podem assumir três estados principais:

- **Normal** – indica que a condição definida na regra não foi violada.  
- **Pending** – ocorre quando há indícios iniciais de violação, mas ainda dentro da janela de avaliação; sinaliza atenção.  
- **Alerting** – indica que a condição definida foi atingida e que o alerta está ativo.

Os estados são representados visualmente no Grafana por cores distintas, favorecendo rápida identificação de anomalias.

#### 1.7.3 Exibição no Dashboard

Na interface principal, os alertas ativos são condensados em um painel específico, permitindo ao usuário verificar rapidamente se há ocorrências em andamento.

<div align="center">
  <sub>Imagem 1: Painel de Alertas no Dashboard</sub><br>
  <img src="../../assets/sprint4/alerta-lista.png" width="100%" alt="Painel de alertas gerais"><br>
  <sup>Autoria própria (2025)</sup>
</div>
<br><br>

Quando um alerta entra em estado *Firing (Alerting)*, ele é exibido imediatamente nessa área, juntamente com a indicação do número de instâncias e o tempo desde o disparo.

#### 1.7.4 Histórico de Alertas

O Grafana mantém um registro completo de todos os estados assumidos por cada alerta. Isso inclui transições entre Normal → Pending → Alerting e seu retorno ao estado estável.  

O histórico possibilita identificar:

- frequência de ocorrência de falhas,  
- horários de maior instabilidade,  
- duração dos estados críticos,  
- consistência da operação ao longo do dia.

<div align="center">
  <sub>Imagem 2: Histórico de Alertas (Exemplo: Montagem)</sub><br>
  <img src="../../assets/sprint4/alerta-historico.png" width="100%" alt="Histórico de estados do alerta"><br>
  <sup>Autoria própria (2025)</sup>
</div>
<br><br>

O gráfico de barras na parte superior permite visualizar, de forma contínua, quanto tempo o alerta permaneceu em cada estado. A listagem inferior detalha cada transição, incluindo horário e severidade.

#### 1.7.5 Exemplo de Alertas Criados

Dois alertas principais foram configurados nesta sprint:

- **Montagem:** monitora condições específicas do fluxo de montagem e gera alerta quando os valores analisados ultrapassam thresholds definidos.  
- **Peças:** avalia inconsistências no comportamento de instalação de peças e sinaliza divergências relevantes.

Ambos seguem a lógica de avaliação periódica e são exibidos conjuntamente no painel.

<div align="center">
  <sub>Imagem 3: Alertas de Montagem e Peças</sub><br>
  <img src="../../assets/sprint4/alerta-cards.png" width="100%" alt="Alertas de montagem e pecas"><br>
  <sup>Autoria própria (2025)</sup>
</div>
<br><br>

Os alertas complementam a visualização oferecida pelos dashboards ao:

- garantir detecção automática de condições críticas;  
- registrar o comportamento temporal das falhas;  
- comunicar o estado atual e histórico ao usuário;  
- apoiar decisões rápidas relacionadas à operação;  
- reforçar o caráter de monitoramento contínuo previsto no wireframe e nas User Stories.

Eles integram o ciclo completo da solução: **ingestão IoT → banco → dashboard → notificação**, promovendo maior segurança e confiabilidade no processo de montagem observada.

## 2. Conexão supabase e grafana

A integração entre o Grafana e o banco de dados do Supabase foi realizada por meio do datasource nativo **PostgreSQL**. Como o Supabase fornece um PostgreSQL gerenciado e acessível externamente, a conexão pode ser estabelecida diretamente no painel de configuração do Grafana, exigindo apenas os parâmetros de autenticação disponibilizados na plataforma.

Essa conexão é essencial para garantir que os dados provenientes da ingestão IoT — após passarem pela fila de mensagens e serem armazenados no banco — possam ser consultados em tempo real pelos dashboards construídos nesta sprint.

### 2.1. Configuração do Datasource PostgreSQL

Para viabilizar a leitura das tabelas criadas no Supabase, foram definidos os seguintes parâmetros:

- **Host URL:** endereço público do banco provisionado pelo Supabase.  
  *Exemplo:* `aws-1-us-east-1.pooler.supabase.com`

- **Database:**  
  `postgres`  
  *(banco padrão fornecido pelo Supabase)*

- **Username:** credencial gerada automaticamente pelo Supabase  
  *(ex.: `postgres.xxxxx...`)*

- **Password:** senha do banco, armazenada no dashboard do Supabase e copiada para o Grafana.

- **Porta:** `5432`  
  *(porta padrão do PostgreSQL)*

- **SSL Mode:** `require`  
  Necessário devido ao uso de conexões seguras pelo serviço gerenciado.

Esses parâmetros garantem comunicação segura, autenticação correta e compatibilidade com a ingestão contínua de dados.

<div align="center">
  <sub>Imagem 1: Configuração da Conexão no Grafana</sub><br>
  <img src="../../assets/sprint4/conexao.png" width="100%" alt="Tela de conexão do Grafana com Supabase"><br>
  <sup>Autoria própria (2025)</sup>
</div>
<br><br>

### 2.2. Validação da Conexão

Após preencher todos os campos, foi utilizado o botão **Save & Test**, que aciona um teste de conectividade entre o Grafana e o Supabase.

O retorno exibido — **“Database Connection OK”** — confirmou que:

- o Grafana conseguiu estabelecer a comunicação com o banco;  
- os parâmetros estavam corretos;  
- o SSL foi negociado com sucesso;  
- as queries poderiam ser executadas diretamente sobre as tabelas criadas na ingestão IoT.

 esse passo habilita todos os dashboards desta sprint, uma vez que os painéis dependem da leitura direta das tabelas de validação e produção.

### 2.3. Papel da Conexão na Arquitetura do Projeto

A conexão Grafana ↔ Supabase cumpre três funções principais:

1. **Disponibilizar dados em tempo real**  
   Os eventos processados pelo consumer IoT tornam-se imediatamente consultáveis nos painéis.

2. **Permitir construção de visualizações dinâmicas**  
   Cada gráfico, tabela ou KPI executa consultas diretamente no banco, refletindo o estado atual da linha de montagem.

3. **Garantir rastreabilidade e histórico**  
   Como o Supabase armazena todos os registros, o Grafana pode apresentar tendências, auditorias e comparações sem necessidade de pré-processamento adicional.

Essa etapa conecta a infraestrutura de ingestão ao ambiente de visualização, completando o fluxo de dados necessário para os dashboards construídos na Sprint 4.

## 3. Grafana

O Grafana foi utilizado como camada de visualização da solução, concentrando os dashboards construídos nesta sprint e organizando-os em seções temáticas (Linha de Montagem, Peças Instaladas, Rodas, Bancos e Alertas). A ferramenta opera integrada ao Supabase por meio do datasource PostgreSQL nativo, permitindo atualização contínua dos indicadores conforme os eventos IoT são processados.

Além da disposição visual dos painéis, foram configuradas variáveis globais para filtragem dinâmica, garantindo que o usuário possa ajustar a visualização sem modificar queries. Essa abordagem aumenta a flexibilidade e mantém os painéis consistentes durante a navegação.

### 3.1. Estratégias de Integração e Portabilidade

A construção dos dashboards adotou princípios de portabilidade para garantir que a solução pudesse ser utilizada com diferentes fontes de dados compatíveis com PostgreSQL, sem alterações significativas de código. As principais práticas foram:

#### **a) Datasource PostgreSQL como conector padrão**

O uso do datasource nativo assegura compatibilidade com qualquer banco que implemente o protocolo PostgreSQL, incluindo Supabase, AWS RDS, Google Cloud SQL ou instâncias locais. As credenciais são configuradas no Grafana e não ficam embutidas nos painéis, o que aumenta a segurança e facilita a migração de ambientes.

#### **b) Queries SQL genéricas e compatíveis com diferentes provedores**

As consultas foram escritas utilizando apenas SQL padrão (ex.: `COUNT`, `GROUP BY`, `date_trunc`, `EXTRACT`).  
Esse padrão evita dependência de extensões específicas e permite que o dashboard funcione em diferentes engines compatíveis.

Exemplo representativo de consulta temporal utilizada nos painéis:

```sql
SELECT
  $__timeGroupAlias(created_at, '1h'),
  COUNT(*) AS total
FROM validacao_montagem
WHERE $__timeFilter(created_at)
GROUP BY 1
ORDER BY 1;
```

As macros do Grafana ($__timeFilter, $__timeGroupAlias) garantem:
- adaptação automática ao intervalo selecionado pelo usuário;
- performance eficiente em séries temporais;
- portabilidade entre ambientes.

#### c) Abstração da lógica via queries centralizadas

Embora os dados utilizados pelos painéis venham diretamente das tabelas de ingestão, as consultas foram estruturadas de forma padronizada para minimizar o acoplamento entre o dashboard e o backend. Essa abordagem facilita a manutenção e permite adaptações sem necessidade de reconfigurar os painéis. Dessa forma:

- **as queries podem ser redirecionadas** para outros bancos ou schemas que sigam o mesmo padrão de estrutura;
- **pequenas mudanças na fonte de dados não afetam a visualização**, desde que os campos essenciais sejam mantidos;
- **o dashboard permanece funcional** mesmo com ajustes na camada de ingestão ou com substituição do Supabase por outra solução compatível.

Essa separação entre armazenamento e visualização reforça o caráter agnóstico da solução e contribui para sua reutilização em diferentes ambientes.

#### d) Tratamento consistente de tempo e timezone

As consultas empregadas utilizam funções compatíveis com qualquer instância PostgreSQL, enquanto o controle de timezone é realizado pelo próprio Grafana. Essa estratégia evita diferenças entre servidores, reduz a necessidade de ajustes manuais e mantém a consistência temporal das visualizações, especialmente em gráficos de séries históricas.

### 3.2 Papel do Grafana na Arquitetura da Solução

O Grafana atua como a camada central de monitoramento da solução, integrando dados provenientes da ingestão IoT ao ambiente de visualização em tempo real. Entre as funções desempenhadas, destacam-se:

- **exibição contínua das métricas operacionais**, organizadas em seções temáticas;  
- **utilização de filtros e variáveis**, permitindo análises segmentadas sem alterações nas consultas;  
- **apresentação de auditorias detalhadas**, incluindo divergências entre valores esperados e recebidos;  
- **configuração de alertas capazes de acionar notificações**, apoiando decisões rápidas;  
- **organização modular dos painéis**, favorecendo a navegabilidade;  
- **estabilidade mesmo com grande volume de dados**, mantendo desempenho adequado para a escalabilidade exigida.

Com esses elementos, o Grafana consolida o painel de controle da sprint, conectando ingestão, armazenamento e acompanhamento contínuo do processo.

## 4. Conclusão

O desenvolvimento do dashboard apresentado nesta sprint consolidou indicadores de produção, qualidade e auditoria em uma estrutura única e integrada. A organização em seções ajuda muito para uma leitura progressiva, da visão geral e tambem do detalhamento operacional.  

Com a conexão ao Supabase e a visualização no Grafana, os dados da linha de montagem passam a ser monitorados em tempo real, garantindo maior rastreabilidade, suporte na tomada de decisão e alinhamento com os princípios da Indústria.   
Essa primeira versão estabelece a base para evoluções para a próxima sprint que vem (5° sprint), ampliando a capacidade de análise e contribuindo para a melhoria do processo produtivo e do dashboard final.
