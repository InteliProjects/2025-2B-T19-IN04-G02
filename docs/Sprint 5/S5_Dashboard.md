# S4 - Dashboard Final

## 1. Introdução e Objetivo do Refinamento

A versão inicial do dashboard, desenvolvida na Sprint 4, priorizou estabilidade, clareza visual e rastreabilidade funcional. Essa abordagem foi intencional para validar a ingestão de dados IoT, a consistência das consultas ao banco e a aderência aos requisitos definidos. Essa estratégia foi adequada ao escopo da Sprint 4, cujo foco estava na validação do fluxo de dados, na consistência das consultas e na aderência aos requisitos funcionais. Com a maturação da solução e a consolidação da ingestão IoT, tornou-se possível avançar para uma etapa de refinamento, incorporando maior interação, parametrização operacional e considerações explícitas de desempenho e escalabilidade.

O refinamento apresentado nesta etapa parte do reconhecimento dessas limitações e assume uma mudança de foco: o dashboard deixa de ser apenas uma camada de visualização e passa a operar como **componente ativo do sistema de monitoramento**, influenciando decisões operacionais e reagindo a condições críticas da linha de montagem, em consonância com abordagens de design de dashboards que defendem a evolução de painéis descritivos para instrumentos de monitoramento e apoio à decisão operacional[[2]](#ref2).


O objetivo deste refinamento é introduzir capacidades que não estavam presentes na versão anterior, com ênfase em:
- controle dinâmico da análise pelo usuário;
- definição e ajuste de alertas em nível operacional;
- ampliação do contexto analítico por meio de integrações de dados;
- melhoria de desempenho e sustentação de consultas em tempo real;
- estruturação do uso e da manutenção do sistema.

As seções a seguir detalham essas evoluções, sempre contrastando as decisões adotadas com as limitações identificadas na Sprint 4.

De forma objetiva, as principais diferenças em relação à versão desenvolvida na Sprint 4 são:

- inclusão de alertas configuráveis com base em condições operacionais;
- introdução de controles avançados por meio de filtros globais e variáveis dinâmicas;
- ampliação das integrações de dados, incorporando análises de consumo, estoque e validação cruzada;
- reorganização das visualizações com foco em hierarquia analítica e redução de ruído;
- documentação completa de uso e manutenção, inexistente na versão anterior.

Essas evoluções deslocam o dashboard de uma ferramenta predominantemente descritiva para um componente ativo de monitoramento e apoio à decisão.


## 2. Evolução em Relação à Sprint 4

A evolução do dashboard em relação à Sprint 4 foi orientada por critérios de maturidade operacional e técnica, e não apenas por ajustes estéticos ou reorganização visual. Enquanto a versão anterior teve como objetivo principal validar o fluxo de dados IoT, a coerência das consultas ao banco e a aderência aos requisitos funcionais, esta versão refinada amplia o papel do dashboard como ferramenta ativa de acompanhamento e apoio à decisão.

As mudanças implementadas concentram-se em três eixos principais: ampliação da capacidade analítica, maior clareza na leitura operacional e aumento do grau de ação possível a partir das informações exibidas. Para isso, foram introduzidos novos painéis, refinadas métricas existentes e reorganizada a forma como os dados são apresentados ao usuário, mantendo consistência com a lógica já validada na Sprint 4.

As subseções a seguir apresentam as principais telas do dashboard refinado. Para cada uma, são mostradas as evoluções em relação à versão anterior, o funcionamento dos indicadores e o papel de cada painel dentro do contexto operacional da linha de montagem.

### 2.1. Visão Geral
O Dashboard de Visão Geral foi projetado para servir como o centro de comando da linha de montagem. Sua principal função é consolidar dados de diferentes etapas do processo produtivo em uma única tela, permitindo que gestores e operadores tomem decisões baseadas em dados em tempo real. Este painel elimina a necessidade de consultas manuais a planilhas ou sistemas isolados, possibilitando uma gestão mais proativa, com a identificação de gargalos e falhas críticas por meio de alertas. Além disso, há uma visibilidade de ponta-a-ponta, desde o volume de produção por hora até a saúde do estoque por peças específicas. A criação de todos esses elementos visa uma otimização do fluxo atual, ajustando o ritmo da linha, evitando sobrecarga e aumentando previsibilidade. Abaixo, é possível visualizar o dashboard e todos os seus elementos de forma ampla.

<br>

<p align="center">
    <em>Dashboard - Visão Geral</em> <br>
    <img src="../../assets/sprint5/visaogeral.png" width="1200"> <br>
    <em>Grafana</em>
</p>

### 2.1.1 - Alertas e Riscos Operacionais

Localizado no canto superior direito, este painel é o termômetro de urgência da fábrica. Construímos, para essa aplicação, 2 tipos de alerta:

<p align="center">
    <em>Dashboard - Alertas</em> <br>
    <img src="../../assets/sprint5/alertas.png" width="600"> <br>
    <em>Grafana</em>
</p>

1. Risco atual de estoque: Monitora a disponibilidade de itens críticos. Quando o status aparece como "Firing" (em disparada), significa que o sistema detectou uma ruptura iminente ou nível abaixo do mínimo de segurança.

<p align="center">
    <em>Dashboard - Regra do alerta</em> <br>
    <img src="../../assets/sprint5/regraestoque.png" width="600"> <br>
    <em>Grafana</em>
</p>


2. Velocidade de consumo: Avalia se o ritmo de retirada de peças está dentro do esperado. O status "Normal" indica que a linha está seguindo o planejamento sem desperdícios ou picos anômalos.


<p align="center">
    <em>Dashboard - Regra do alerta</em> <br>
    <img src="../../assets/sprint5/regravelocidade.png" width="600"> <br>
    <em>Grafana</em>
</p>

### 2.1.2 - Ranking de Consumo

Este conjunto de gauges (medidores) monitora categorias específicas (SIE, GNF, HIS, etc.). A cor Vermelha nestes gráficos representa um alto consumo além do normal. Quando um círculo atinge o nível vermelho, o gestor deve investigar se há uma falha na montagem, erro de leitura ou se a demanda real superou drasticamente a planejada. O objetivo é manter os indicadores nas zonas verde ou amarela para garantir a estabilidade do giro de estoque.

<br>

<p align="center">
    <em>Dashboard - Ranking de consumo</em> <br>
    <img src="../../assets/sprint5/rankingdeconsumo.png" width="600"> <br>
    <em>Grafana</em>
</p>

No Ranking de Consumo, o SQL extrai a soma do consumo real de componentes a partir de uma visão consolidada (vw_consumo_diario_pr). Esta consulta é altamente dinâmica: ela utiliza variáveis de filtro para focar em grupos específicos (como bancos ou rodas) e respeita o intervalo de tempo selecionado no dashboard. O resultado é uma lista priorizada que mostra quais componentes estão tendo maior saída, permitindo um controle rigoroso do giro de estoque.

```
SELECT
codigo_pr,
SUM(consumo_real) AS consumo_total
FROM vw_consumo_diario_pr
WHERE
codigo_pr IN ($pr_banco)
AND dia BETWEEN $__timeFrom() AND $__timeTo()
GROUP BY codigo_pr
ORDER BY consumo_total DESC;
```
---

<br><br>
### 2.1.3 - Eficiência e Qualidade

 O KPI de peças corretas mede a precisão da montagem. Um valor abaixo de 100% indica que peças foram montadas incorretamente ou precisaram de re-trabalho. É essencial para o controle de qualidade.


<p align="center">
    <em>Dashboard - Peças corretas</em> <br>
    <img src="../../assets/sprint5/pecascorretas.png" width="400"> <br>
    <em>Grafana</em>
</p>

O cálculo de Peças Corretas funciona como o termômetro de conformidade da montagem. O SQL processa a tabela de validação e realiza um cálculo percentual entre os registros com status 'OK' e o volume total de montagens. Para garantir a robustez do sistema, aplicamos a função NULLIF, que evita erros de divisão por zero caso o sistema seja iniciado sem dados, resultando em um indicador de precisão (First Pass Yield) sempre confiável. Abaixo, o código SQL utilizado:

```
SELECT ROUND( 100.0 * COUNT(*) FILTER (WHERE v.status = 'OK') / NULLIF(COUNT(*),0) , 1) AS percentual_ok FROM validacao_montagem v;
```
---
<br><br>
O grafo que possui título de "finalizado X Em produção" é um gráfico de pizza que mostra o balanço do inventário em processo. No exemplo, 76% dos veículos estão em produção, o que sugere uma linha densa e ativa, enquanto 24% já foram concluídos no ciclo atual.

<p align="center">
    <em>Dashboard - Finalizados x Em produção</em> <br>
    <img src="../../assets/sprint5/finxemprod.png" width="400"> <br>
    <em>Grafana</em>
</p>

Esta consulta utiliza uma lógica de Common Table Expressions (CTE) para mapear o status atual de cada veículo na fábrica. Através do comando DISTINCT ON (pin), o sistema identifica o último evento registrado para cada chassi, determinando sua posição exata. O gráfico então compara o montante histórico de veículos já concluídos contra aqueles que ainda estão circulando pelas estações (Work in Progress), excluindo o estágio final (M313) para não duplicar a contagem de itens já prontos. SQL utilizado:

```
WITH ultimo_evento AS (
SELECT DISTINCT ON (pin)
pin,
stage
FROM eventos_montagem
ORDER BY pin, recebido_em DESC
)
SELECT
(SELECT COUNT(*) FROM veiculos_produzidos) AS finalizados,
COUNT(*) FILTER (WHERE stage != 'M313') AS em_producao
FROM ultimo_evento;
```

### 2.1.4 - Volume e mix de produção

Produção por hora: Um gráfico de barras temporais que permite identificar os picos de produtividade ao longo do turno. É ideal para identificar em quais horários a linha performa melhor ou onde ocorrem paradas não planejadas.

<p align="center">
    <em>Dashboard - Produção por hora</em> <br>
    <img src="../../assets/sprint5/producaohora.png" width="800"> <br>
    <em>Grafana</em>
</p>

A consulta de Produção por Hora é responsável por medir a cadência da fábrica ao longo do tempo. Ela realiza o truncamento temporal dos registros de saída, agrupando todos os veículos finalizados dentro de janelas de 60 minutos. Essa lógica permite que o gestor visualize flutuações de produtividade em tempo real, identificando picos de eficiência ou quedas de rendimento que podem sinalizar paradas não planejadas na linha.

```
SELECT
date_trunc('hour', data_producao) AS hora,
COUNT(*) AS quantidade
FROM veiculos_produzidos
GROUP BY hora
ORDER BY hora;
```

Produção por modelo: Este gráfico detalham o "mix" de produtos. Eles informam quais modelos (ex: Saveiro, Track, Nivus) já foram produzidos. Isso é vital para a logística, pois modelos diferentes exigem componentes diferentes e tempos de montagem distintos.


<p align="center">
    <em>Dashboard - Produção por Modelo</em> <br>
    <img src="../../assets/sprint5/prodxmodelo.png" width="800"> <br>
    <em>Grafana</em>
</p>

Por fim, a Produção por Modelo quantifica a entrega final segmentada por variante de produto. Ao agrupar os dados da tabela de veículos produzidos com suas descrições comerciais, o sistema gera um ranking de volume por modelo. Essa informação é vital para o planejamento logístico e comercial, pois demonstra claramente quais produtos estão dominando a saída da fábrica no período selecionado.

```
SELECT
v.modelo_descricao AS nome_modelo,
COUNT(*) AS total
FROM veiculos_produzidos p
JOIN veiculos v ON v.pin = p.pin
GROUP BY v.modelo_descricao
ORDER BY total DESC;
```

Modelo x Estação: Este gráfico mostra a quantidade de veículos que já passaram por cada estação. Além disso, é possível filtrar por tipo de modelo para o gráfico plotar quantos carros do modelo filtrado já passaram pelas estações.

<p align="center">
    <em>Dashboard - Modelo x Estação (geral)</em> <br>
    <img src="../../assets/sprint5/modxestacao.png" width="600"> <br>
    <em>Grafana</em>

A consulta de Modelo x Linha de Montagem mapeia a carga de trabalho em cada estação. Ela realiza um cruzamento entre os eventos de montagem e o cadastro técnico dos veículos. A lógica foi desenhada para suportar filtros múltiplos: o operador pode visualizar a ocupação geral da fábrica ou filtrar apenas modelos específicos. Isso ajuda a entender como a complexidade de diferentes veículos impacta o tempo de permanência em cada estágio da montagem.

```
SELECT
e.stage,
COUNT(*) AS total
FROM eventos_montagem e
JOIN veiculos v ON v.pin = e.pin
WHERE
(
'${model:raw}' = 'ALL'
OR v.modelo_descricao = ANY (string_to_array('${model:raw}', ','))
)
AND
(
'${stage:raw}' = 'ALL'
OR e.stage = ANY (string_to_array('${stage:raw}', ','))
)
GROUP BY e.stage
ORDER BY total DESC;
```




### 2.2. Consumo
- Rui

### 2.3. Estoque

A tela de **Estoque** foi concebida para apoiar decisões relacionadas ao abastecimento e à mitigação de risco de ruptura, integrando informações de volume disponível, ritmo de consumo e relevância operacional das peças. O foco desta visualização não é apenas informar níveis absolutos de estoque, mas contextualizar esses valores frente ao comportamento da produção, permitindo análises comparativas e priorização operacional.

Os dados apresentados nesta tela foram construídos a partir de uma **base de referência fornecida pelo projeto**, complementada por cálculos analíticos que simulam o comportamento de consumo ao longo do tempo. Essa abordagem foi adotada para viabilizar a análise de risco e a visualização de cenários operacionais em um ambiente acadêmico, mantendo coerência com práticas reais de planejamento e controle de estoque industrial.

<p align="center">
  <em>Figura X - Tela de Estoque</em><br>
  <img src="../../assets/sprint5/estoque.png" width="100%"><br>
  <em>Autoria própria (2025)</em>
</p>

#### 2.3.1 Origem dos Dados e Premissas Adotadas

A base inicial utilizada contém, para cada código de peça (`codigo_pr`), as seguintes informações:

- modelo do veículo associado;
- estoque total disponível;
- demanda observada no período recente.

Essa base foi utilizada como ponto de partida para a construção das *views* analíticas consumidas pelo dashboard. A demanda média diária foi calculada a partir do histórico de consumo consolidado em uma janela temporal fixa (últimos dias), assumindo comportamento médio estável ao longo do período analisado.

É importante destacar que os valores apresentados representam uma **simulação controlada**, cujo objetivo é demonstrar o funcionamento do dashboard, a lógica de cálculo dos indicadores e a capacidade da solução de apoiar decisões operacionais, e não reproduzir fielmente o estoque real da planta.

#### 2.3.2 Estoque x Demanda

<p align="center">
  <em>Figura X – Relação entre estoque total e demanda média diária por código de peça</em><br>
  <img src="../../assets/sprint5/estoque_demanda.png" width="100%"><br>
  <em>Autoria própria (2025)</em>
</p>

A visualização  **Estoque x Demanda** compara, para cada `codigo_pr`, o estoque total disponível com a demanda média diária estimada. Essa visualização permite avaliar a pressão exercida pelo consumo sobre o estoque, introduzindo uma leitura temporal ao volume disponível.

Mesmo em cenários onde o estoque absoluto aparenta ser elevado, a comparação com a demanda média diária possibilita identificar itens que podem se tornar críticos em curto prazo.

A consulta utilizada para alimentar esse painel é:

```sql
SELECT
  codigo_pr,
  estoque_total,
  demanda_media_diaria
FROM vw_risco_estoque_pr
ORDER BY estoque_total DESC;
```
A view `vw_risco_estoque_pr` consolida os valores de estoque e demanda média diária, abstraindo a lógica de cálculo da camada de visualização e favorecendo desempenho e manutenibilidade.

#### 2.3.3 Ranking de Risco de Estoque

<p align="center"> <em>Figura Y – Ranking de risco baseado em dias de cobertura de estoque</em><br> <img src="../../assets/sprint5/ranking_risco_estoque.png" width="100%"><br> <em>Autoria própria (2025)</em> </p>

O Ranking de Risco de Estoque utiliza a métrica de dias de cobertura, calculada a partir da relação entre o estoque total disponível e a demanda média diária estimada. Esse indicador expressa, em unidades de tempo, por quanto tempo a operação pode ser sustentada sem reabastecimento.

A ordenação crescente por dias de cobertura destaca os códigos de peça com menor margem de segurança operacional, permitindo priorização objetiva de ações. A consulta responsável por esse ranking é:

```sql 
SELECT
  codigo_pr,
  dias_de_cobertura
FROM vw_risco_estoque_pr
ORDER BY dias_de_cobertura ASC
LIMIT 10;
```

A limitação aos itens mais críticos reduz ruído informacional e direciona a atenção do usuário para decisões de curto prazo.

#### 2.3.4 Saída de Peças do Estoque

<p align="center"> <em>Figura W – Distribuição de saída de peças do estoque por categoria</em><br> <img src="../../assets/sprint5/saida.png" width="100%"><br> <em>Autoria própria (2025)</em> </p>

O painel de Saída de Peças do Estoque apresenta a distribuição do consumo por categoria, permitindo identificar quais grupos concentram maior fluxo de saída. Essa visualização auxilia na compreensão do mix produtivo e do impacto de determinadas categorias sobre o giro de estoque.

A tela de Estoque integra informações de volume disponível, demanda média, horizonte de cobertura e relevância operacional das peças. Mesmo operando sobre dados simulados, a lógica adotada reproduz práticas reais de planejamento e controle de estoque, permitindo validar o comportamento do dashboard, testar cenários e demonstrar seu potencial como ferramenta de apoio à decisão no contexto da linha de montagem.

```sql
SELECT
  codigo_pr,
  ROUND(AVG(percentual_mix), 2) AS mix_medio
FROM vw_mix_pr
WHERE
  dia BETWEEN $__timeFrom() AND $__timeTo()
GROUP BY codigo_pr
ORDER BY mix_medio DESC;
```

### 2.4. Roda e Banco

A tela de **Roda e Banco** concentra os indicadores relacionados à qualidade da instalação de componentes críticos da linha de montagem. O objetivo desta visualização é permitir o monitoramento contínuo de falhas, a identificação de padrões recorrentes e a rastreabilidade detalhada de erros, conectando indicadores agregados a eventos individuais de montagem.

A organização da tela segue uma hierarquia analítica clara: indicadores sintéticos no topo, diagnósticos por tipo de peça no nível intermediário e auditoria detalhada na base, permitindo que o usuário avance progressivamente da visão geral ao detalhamento operacional.

<p align="center">
  <em>Figura X – Tela Roda e Banco</em><br>
  <img src="../../assets/sprint5/roda_banco.png" width="100%"><br>
  <em>Autoria própria (2025)</em>
</p>

#### 2.4.1 Taxa de Falha – Rodas e Bancos

<p align="center">
  <em>Figura X – Indicadores de taxa de falha para rodas e bancos</em><br>
  <img src="../../assets/sprint5/roda_banco_taxa_falha.png" width="100%"><br>
  <em>Autoria própria (2025)</em>
</p>

Os indicadores de **Taxa de Falha das Rodas** e **Taxa de Falha Geral dos Bancos** apresentam o percentual de instalações incorretas em relação ao total de eventos registrados para cada tipo de peça. Esses KPIs funcionam como ponto inicial de atenção, permitindo identificar rapidamente se a etapa opera dentro de padrões aceitáveis.

O cálculo da taxa de falha é realizado a partir da razão entre eventos com status de erro e o total de instalações registradas, conforme a consulta a seguir:

```sql
SELECT 
  ROUND(
    100.0 * SUM(CASE WHEN v.status IN ('ERRO','ERRADO') THEN 1 ELSE 0 END) 
    / COUNT(*), 
  2
  ) AS taxa_falha_percent
FROM public.pecas_instaladas p
JOIN public.validacao_montagem v 
  ON p.pin = v.pin
WHERE p.codigo_pr = 'RAD';
```

A mesma lógica é aplicada para bancos, variando apenas o código da peça ou o filtro por tipo de componente. A apresentação percentual facilita comparações ao longo do tempo e entre categorias distintas.

#### 2.4.2 Erro por Tipo de Peça

<p align="center"> <em>Figura Y – Distribuição de erros por tipo/modelo de peça</em><br> <img src="../../assets/sprint5/erro_tipo_peca.png" width="100%"><br> <em>Autoria própria (2025)</em> </p>

O painel Erro x Tipo de Peça apresenta a distribuição de erros e acertos por modelo específico, permitindo identificar padrões associados a códigos ou variações de peças. Essa visualização é fundamental para detectar problemas relacionados a lote, abastecimento ou instruções de montagem.

A consulta utilizada considera o filtro dinâmico da variável ${pr_banco}, permitindo análise segmentada:

```sql 
SELECT
  COALESCE(v.valor, m.codigo_recebido) AS modelo_peca,
  COUNT(*) FILTER (WHERE m.status = 'ERRADO') AS erros,
  COUNT(*) FILTER (WHERE m.status = 'OK') AS ok
FROM validacao_montagem m
LEFT JOIN dicionario_pr_valores v
       ON v.codigo = m.categoria
      AND v.valor = m.codigo_recebido
WHERE m.categoria = ${pr_banco:sqlstring}
  AND m.criado_em >= NOW() - INTERVAL '30 days'
GROUP BY modelo_peca
ORDER BY erros DESC;
```

Esse painel permite identificar rapidamente concentrações anormais de erro em modelos específicos, direcionando investigações mais aprofundadas.

#### 2.4.3 Peças com Maior Índice de Falha

<p align="center"> <em>Figura Z – Ranking de peças com maior índice de falha</em><br> <img src="../../assets/sprint5/maior_indice_falha.png" width="100%"><br> <em>Autoria própria (2025)</em> </p>

O ranking de Peças com Maior Índice de Falha evidencia quais combinações de categoria e código esperado concentram maior volume de erros. Essa visualização prioriza itens críticos e auxilia na identificação de causas estruturais.

```sql 
SELECT
    m.categoria AS codigo_pr,
    m.codigo_esperado AS valor_esperado,
    COUNT(*) AS erros
FROM validacao_montagem m
WHERE m.status = 'ERRADO'
  AND m.categoria IN (
      SELECT unnest(string_to_array('${pr_banco:csv}', ','))
  )
GROUP BY m.categoria, m.codigo_esperado
ORDER BY m.categoria, erros DESC;
```

A utilização da variável ${pr_banco} permite adaptar o ranking conforme o foco da análise, mantendo o painel flexível para diferentes cenários.

#### 2.4.4 Auditoria – Esperado x Instalado

<p align="center"> <em>Figura W – Tabela de auditoria de eventos de montagem</em><br> <img src="../../assets/sprint5/esperado_instalado.png" width="100%"><br> <em>Autoria própria (2025)</em> </p>

A tabela Esperado x Instalado representa a camada de auditoria da tela, listando eventos individuais com divergência entre o código esperado e o código recebido. Essa visualização conecta os indicadores agregados aos registros concretos que os originaram.

```sql 
SELECT
  m.pin,
  m.categoria AS codigo_pr,
  d.categoria AS macro_categoria,
  m.codigo_esperado,
  m.codigo_recebido,
  m.status,
  v.modelo AS modelo_item,
  v.descricao AS descricao_pr,
  m.criado_em
FROM validacao_montagem m
JOIN dicionario_pr d 
      ON d.codigo = m.categoria
LEFT JOIN dicionario_pr_valores v
       ON v.codigo = m.categoria
      AND v.valor = m.codigo_recebido
WHERE d.tipo_peca = ${tipo_peca:sqlstring}
  AND m.status = 'ERRADO'
ORDER BY m.criado_em DESC
LIMIT 100;
```
Essa tabela permite identificar recorrências, analisar padrões por PIN ou modelo e validar a consistência dos dados registrados pelo sistema.

#### 2.4.5 Validação Geral das Peças Instaladas

<p align="center"> <em>Figura V – Validação geral das peças instaladas (OK x ERRADO)</em><br> <img src="../../assets/sprint5/validacao_geral.png" width="100%"><br> <em>Autoria própria (2025)</em> </p>

O painel de Validação Geral apresenta a proporção entre instalações corretas e incorretas para o tipo de peça selecionado, oferecendo uma visão consolidada da qualidade da etapa.

```sql 
SELECT 
  v.status,
  COUNT(*) AS total
FROM public.pecas_instaladas p
JOIN public.validacao_montagem v 
  ON p.pin = v.pin
JOIN public.dicionario_pr d
  ON d.codigo = p.codigo_pr
WHERE d.tipo_peca = ${tipo_peca:sqlstring}
GROUP BY v.status
ORDER BY v.status;
```

Esse indicador complementa os KPIs de falha ao evidenciar a dimensão absoluta dos erros em relação ao volume total processado.

A tela de Roda e Banco consolida indicadores de falha, diagnósticos por tipo de peça, rankings de criticidade e auditoria detalhada em uma única visão integrada. [[1]](#ref1)Essa organização permite que o dashboard atue como ferramenta de monitoramento contínuo da qualidade, apoiando a identificação precoce de problemas, a priorização de ações corretivas e a rastreabilidade completa dos eventos de montagem.

## 3. Arquitetura Atualizada do Dashboard 

<p align="center">
    <strong>Versão atualizada da arquitetura</strong><br>
    <img src="../../assets/sprint4/diagramav2.png" width="1200"><br>
    <em>Autoria própria (2025)</em>
</p>

A arquitetura que sustenta o dashboard refinado foi evoluída para garantir **confiabilidade operacional**, **rastreabilidade ponta a ponta** e **desempenho consistente**, mesmo sob ingestão contínua de eventos da linha de montagem. O foco desta atualização não está apenas na visualização, mas na solidez do fluxo completo de dados, desde a captura no chão de fábrica até a apresentação dos indicadores.

O dashboard passa a operar sobre uma arquitetura em camadas bem definidas: **percepção**, **comunicação**, **processamento** e **aplicação**, garantindo separação clara de responsabilidades e reduzindo acoplamentos desnecessários.

### 3.1 Camada de Percepção (Chão de Fábrica)

Na base da arquitetura encontram-se os sensores e atuadores responsáveis pela coleta e execução das operações físicas na linha de montagem. Essa camada inclui:

- sensores de torque, presença, posição e verificação de instalação;
- sensores ópticos (Keyence / SICK);
- atuadores inteligentes (Atlas Copco) e pneumáticos (Festo).

Os sensores operam de forma contínua e fornecem dados diretamente aos controladores lógicos programáveis (PLCs), garantindo aquisição confiável e determinística das informações críticas de montagem.

### 3.2 Camada de Comunicação e Controle

A camada de comunicação é responsável por concentrar, organizar e transmitir os dados capturados no chão de fábrica. Os principais elementos são:

- **PLCs industriais** (Siemens S7-1500 / S7-1200, Phoenix Contact, Rockwell), que:
  - atuam como controladores lógicos e *edge devices*;
  - realizam leitura contínua dos sensores;
  - publicam eventos de montagem via MQTT sobre TCP/IP.

- **Gateway FIS-IoT local**, executado em hardware industrial (Dell / Advantech), que:
  - recebe mensagens MQTT provenientes dos PLCs;
  - atua como ponto de concentração e normalização dos dados;
  - garante envio confiável para a camada de processamento;
  - conta com alimentação protegida por **UPS industrial** e redundância de comunicação via **4G/LTE (failover)**.

A rede física combina Ethernet industrial (Profinet / Modbus TCP) e mecanismos de redundância, reduzindo o risco de perda de dados em cenários de falha de infraestrutura.

### 3.3 Camada de Processamento e Persistência

A camada de processamento é responsável por transformar eventos brutos em informações estruturadas e prontas para análise. Nela estão concentrados:

- **Banco de dados relacional (PostgreSQL / DB2 no contexto corporativo)**, que:
  - armazena dados normalizados de veículos, peças instaladas e validações;
  - mantém histórico completo de eventos e decisões de validação.

- **Serviços de ingestão e validação**, responsáveis por:
  - consumir mensagens provenientes do broker;
  - persistir eventos de montagem;
  - aplicar regras de negócio para validação automática (OK, ERRADO, AUSENTE, EXCEDENTE);
  - registrar o resultado final em tabelas específicas de auditoria.

- **Modelagem analítica por views**, que consolida:
  - consumo diário;
  - médias móveis;
  - mix de consumo;
  - risco de estoque e dias de cobertura.

Essa abordagem desloca o esforço computacional para a camada de banco de dados, reduzindo complexidade nas visualizações e garantindo desempenho estável para consultas frequentes.

### 3.4 Camada de Aplicação e Visualização

Na camada superior encontram-se os sistemas consumidores dos dados processados, incluindo:

- **Serviços corporativos (FIS-KERN, FIS-QS)**, responsáveis por:
  - interpretar dados de produção e qualidade;
  - coordenar o fluxo de veículos na linha;
  - gerar registros operacionais e históricos.

- **Servidor Web e APIs REST**, que:
  - expõem dados consolidados para consumo por aplicações internas;
  - suportam integrações futuras com outros sistemas.

- **Dashboard (Grafana)**, que:
  - consome exclusivamente dados estruturados e *views* analíticas;
  - utiliza variáveis e filtros dinâmicos;
  - apresenta indicadores operacionais, diagnósticos e auditorias;
  - configura alertas baseados em métricas consolidadas.

O dashboard não executa lógica de negócio crítica, atuando apenas como camada de visualização e monitoramento, o que garante clareza arquitetural e facilidade de manutenção.

No contexto desta implementação, o banco de dados relacional é provido pelo Supabase, que oferece uma instância PostgreSQL gerenciada, acessada diretamente pelo Grafana em modo leitura. A ingestão de eventos IoT ocorre de forma assíncrona por meio do RabbitMQ, que atua como camada de desacoplamento entre a linha de montagem e o processamento analítico, garantindo resiliência e estabilidade mesmo sob picos de eventos.


### 3.5 Benefícios da Arquitetura para o Dashboard Refinado

A arquitetura atualizada oferece benefícios diretos para o funcionamento do dashboard:

- **Rastreabilidade ponta a ponta**, do sensor ao indicador visual;
- **Resiliência operacional**, com UPS e comunicação redundante;
- **Baixa latência percebida**, com processamento próximo à fonte;
- **Escalabilidade**, viabilizada por separação de camadas e uso de views;
- **Manutenibilidade**, com regras de negócio centralizadas fora do painel.

Essa base técnica garante que o dashboard refinado opere de forma confiável, suportando análises em tempo quase real e fornecendo informações consistentes para apoio à tomada de decisão no contexto da linha de montagem.


## 4. Alertas Personalizáveis (Nível Engenharia) 
- Rui

## 5. Controles Avançados e Interação

Os controles avançados do dashboard foram concebidos para oferecer **flexibilidade analítica e segmentação dinâmica dos dados**, sem comprometer a segurança do ambiente produtivo. O sistema não atua como controlador direto da linha, mas como uma camada de **exploração, diagnóstico e apoio à decisão**, respeitando a separação entre visualização e operação industrial.

### 5.1 Variáveis Globais e Filtros Paramétricos

O dashboard utiliza variáveis globais nativas do Grafana, alimentadas diretamente pelo banco de dados, permitindo que o usuário altere o contexto de análise sem necessidade de modificação manual das consultas SQL. As principais variáveis configuradas são:

- **`model`**  
  Permite filtrar as visualizações por modelo de veículo, a partir da consulta:
  ```sql
  SELECT DISTINCT modelo_descricao FROM veiculos ORDER BY modelo_descricao.
  ```
  Essa variável impacta análises de consumo, estoque e falhas associadas a configurações específicas de produto.

- **`stage`** 
    Permite segmentar eventos por etapa do processo produtivo, utilizando:
    
    ```sql
    SELECT DISTINCT stage FROM eventos_montagem ORDER BY stage;
    ```
    Esse filtro é relevante para análises temporais e rastreabilidade por estágio da montagem.

- **`pr_banco`** 
    Permite selecionar códigos de peças específicos, conforme:
    ```sql 
    SELECT codigo FROM dicionario_pr ORDER BY codigo;
    ```
    Essa variável é utilizada principalmente nas telas de erro, falha por peça e auditoria de montagem.

- **`tipo_peca`** 
    Permite alternar o contexto analítico entre categorias de componentes (ex.: rodas, bancos), por meio de:
    ```sql 
    SELECT DISTINCT tipo_peca FROM dicionario_pr ORDER BY tipo_peca;
    ```
    Essa variável controla de forma centralizada KPIs, gráficos comparativos e tabelas de validação.

O uso dessas variáveis garante que um único conjunto de painéis atenda múltiplos cenários operacionais, reduzindo redundância e aumentando a escalabilidade do dashboard.

### 5.2 Interação Analítica Progressiva

As telas foram estruturadas seguindo um modelo de **interação progressiva**, no qual o usuário inicia a análise a partir de indicadores agregados e pode aprofundar o nível de detalhe conforme a necessidade. Esse fluxo é sustentado por:

- KPIs sintéticos de alto nível (ex.: taxa de falha);
- gráficos intermediários por peça, modelo ou categoria;
- tabelas detalhadas com registros individuais de eventos e validações.

Essa abordagem evita sobrecarga cognitiva e reduz o risco de interpretações equivocadas, pois cada camada de detalhe é acessada de forma intencional.

### 5.3 Controles Analíticos sem Impacto Operacional

Todos os controles implementados atuam exclusivamente na **camada de visualização**. O dashboard não executa comandos de escrita, não altera dados históricos e não interfere nos fluxos da linha de produção. Dessa forma:

- a integridade dos dados é preservada;
- o uso simultâneo por múltiplos usuários não gera conflitos;
- o sistema permanece seguro mesmo sob uso intensivo.

Essa separação reforça o papel do dashboard como ferramenta de **monitoramento e diagnóstico**, e não como sistema de automação industrial.

### 5.4 Apoio à Tomada de Decisão

A combinação entre variáveis globais, filtros temporais e visualizações correlacionadas permite ao usuário realizar análises exploratórias, como:

- identificação de peças com maior impacto no índice de falhas;
- avaliação de comportamento anômalo em períodos específicos;
- priorização de itens críticos a partir da combinação de falha, consumo e estoque.

Como exemplo prático, o usuário pode selecionar um tipo de peça específico, restringir o período de análise e observar simultaneamente:

- a variação da taxa de falha;
- o impacto dessa peça no mix de consumo;
- sua posição relativa no ranking de risco de estoque.

Essa combinação de controles permite análises que não seriam possíveis na versão anterior do dashboard. Com isso, o dashboard ultrapassa a função meramente descritiva e passa a apoiar decisões operacionais e estratégicas baseadas em dados.

### 5.5 Padronização da Experiência de Uso

Os controles seguem padrões consistentes de nomenclatura, comportamento e apresentação visual em todas as telas. Essa padronização reduz a curva de aprendizado, minimiza erros de uso e facilita a expansão futura do dashboard com novas métricas ou módulos analíticos, sem ruptura da experiência do usuário.

## 6. Integrações Expandidas

O dashboard refinado foi projetado para operar de forma integrada ao ecossistema de dados da linha de montagem, evitando dependência de uma única fonte e garantindo **coerência entre produção, qualidade e planejamento operacional**. As integrações implementadas ampliam o contexto analítico disponível ao usuário e reforçam o papel do dashboard como ponto central de observabilidade do sistema.

### 6.1 Integração com Pipeline IoT e Mensageria

Os dados consumidos pelo dashboard são originados de eventos IoT capturados no chão de fábrica e ingeridos de forma assíncrona por meio do **RabbitMQ**. Essa integração permite:

- desacoplamento entre a geração de eventos e o consumo analítico;
- absorção de picos de mensagens sem perda de dados;
- resiliência operacional em cenários de instabilidade temporária.

A mensageria atua como camada intermediária entre PLCs, gateway IoT e banco de dados, garantindo que o dashboard opere sempre sobre dados persistidos e validados, sem acesso direto aos dispositivos de campo.

### 6.2 Integração com Banco de Dados Relacional (Supabase / PostgreSQL)

O dashboard está conectado a uma instância PostgreSQL gerenciada pelo **Supabase**, que centraliza dados operacionais, históricos e analíticos. Essa integração possibilita:

- acesso unificado a dados de produção, validação de montagem, consumo e estoque;
- uso de *views* analíticas compartilhadas entre diferentes sistemas;
- padronização de consultas e regras de negócio no nível do banco.

O Grafana consome exclusivamente dados em modo leitura, reforçando a separação entre visualização e operação.

### 6.3 Integração entre Domínios Operacionais

Uma das principais evoluções desta versão do dashboard é a **integração lógica entre diferentes domínios de análise**, que antes eram observados de forma isolada. Exemplos incluem:

- correlação entre **falhas de montagem** e **tipo de peça**;
- análise conjunta de **consumo**, **mix produtivo** e **estoque**;
- priorização operacional baseada na combinação de **qualidade**, **volume** e **risco de ruptura**.

Essa integração é viabilizada por chaves comuns (PIN, código de peça, modelo de veículo) e pela modelagem relacional adotada no banco.

### 6.4 Integração com Sistemas Corporativos

No contexto arquitetural apresentado, o dashboard está alinhado à convivência com sistemas corporativos como **FIS-KERN** e **FIS-QS**, que utilizam os mesmos dados persistidos para coordenação do fluxo produtivo e controle de qualidade. Embora o dashboard não execute ações nesses sistemas, ele:

- consome dados consistentes com os sistemas operacionais;
- oferece uma camada de leitura analítica complementar;
- pode ser utilizado como apoio visual para decisões tomadas nesses sistemas.

Essa coexistência evita duplicidade de lógica e garante alinhamento entre operação e análise.

### 6.5 Preparação para Integrações Futuras

A arquitetura adotada permite expansão das integrações sem necessidade de refatoração estrutural do dashboard. Entre extensões possíveis estão:

- integração com sistemas de planejamento (MRP / ERP);
- inclusão de dados financeiros reais para análise de impacto econômico;
- consumo de dados externos para comparação de desempenho entre linhas ou plantas.

Essa capacidade de evolução reforça o caráter escalável e estratégico do dashboard refinado, indo além de uma solução pontual ou acadêmica.

## 7. Visualização e UX Refinados
## 7. Visualização e UX Refinados

A camada de visualização do dashboard foi refinada com foco em **legibilidade operacional**, **redução de carga cognitiva** e **orientação à decisão**, indo além da simples apresentação gráfica de dados. As escolhas de layout, cores e hierarquia visual foram feitas para permitir leitura rápida em ambiente industrial e interpretação correta mesmo sob pressão operacional.

### 7.1 Hierarquia Visual e Organização da Informação

As telas seguem uma hierarquia consistente de leitura, estruturada em três níveis:

1. **Indicadores sintéticos (KPIs)** no topo, que comunicam rapidamente o estado geral do processo;
2. **Visualizações analíticas intermediárias**, que explicam o comportamento por peça, modelo ou categoria;
3. **Tabelas de auditoria**, posicionadas na base, para investigação detalhada e rastreabilidade.

Essa organização garante que o usuário não precise interpretar tabelas complexas sem antes compreender o contexto geral, reduzindo erros de leitura e decisões precipitadas.

### 7.2 Escolha de Tipos de Gráficos

Os tipos de visualização foram selecionados de acordo com o objetivo analítico de cada métrica:

- **Cards numéricos** para KPIs de estado (taxa de falha, volume, proporção);
- **Gráficos de barras** para comparação entre peças, modelos e categorias;
- **Séries temporais** para análise de tendência e comportamento ao longo do tempo;
- **Gráficos de proporção** (donut) para leitura rápida de distribuição entre estados (OK x ERRADO);
- **Tabelas** para auditoria e validação individual de eventos.

Essa adequação entre métrica e visualização evita ambiguidades e melhora a eficiência cognitiva do dashboard.

### 7.3 Uso de Cores, Thresholds e Destaques Visuais

A paleta de cores foi aplicada de forma semântica e consistente:

- **Verde** para estados esperados ou dentro do padrão;
- **Vermelho** para falhas, desvios ou condições críticas;
- **Cores neutras** para contexto e valores intermediários.

Thresholds visuais foram configurados para destacar automaticamente situações de risco, permitindo que o usuário identifique anomalias sem necessidade de leitura detalhada de valores absolutos.

### 7.4 Consistência Visual e Padrões de Interação

Todos os painéis seguem padrões consistentes de:

- nomenclatura de métricas;
- posicionamento de filtros;
- legendas e unidades de medida;
- comportamento ao aplicar variáveis globais.

Essa consistência reduz a curva de aprendizado, facilita o uso por diferentes perfis de usuário e minimiza erros de interpretação, especialmente em análises rápidas.

### 7.5 Suporte à Análise Exploratória

O refinamento de UX permite que o usuário realize análises exploratórias de forma intuitiva, combinando:

- filtros globais;
- seleção de períodos;
- correlação visual entre painéis da mesma tela.

Ao alterar um filtro, todas as visualizações se atualizam de forma sincronizada, permitindo observar imediatamente impactos em KPIs, gráficos e tabelas, sem necessidade de navegação adicional.

### 7.6 Adequação ao Contexto Operacional

O dashboard foi concebido para uso em ambiente industrial, onde decisões precisam ser tomadas com rapidez. Por isso:

- o excesso de elementos visuais foi evitado;
- textos longos foram substituídos por rótulos claros;
- a leitura dos principais indicadores é possível em poucos segundos.

Essas decisões tornam o dashboard adequado tanto para acompanhamento contínuo quanto para análises pontuais em reuniões operacionais ou de gestão.

O refinamento de visualização e UX contribui diretamente para a eficácia do dashboard como ferramenta de monitoramento e apoio à decisão, garantindo que a informação certa seja percebida no momento certo, com o nível de detalhe adequado ao contexto de uso.


## 8. Desempenho, Escalabilidade e Engenharia de Dados

A arquitetura do dashboard foi concebida com foco em **desempenho operacional**, **escalabilidade progressiva** e **boas práticas de engenharia de dados**, garantindo estabilidade mesmo com aumento de volume, frequência de eventos e número de usuários simultâneos.

As decisões técnicas adotadas priorizam leitura eficiente, separação de responsabilidades e redução de carga computacional na camada de visualização.

### 8.1 Estratégia de Modelagem e Normalização de Dados

<div align="center">
  <small><strong style="font-size: 12px;">FIGURA X – Modelagem Banco Atualizada</strong></small><br>
  <img src="../../assets/sprint3/arquitetura_atualizada.png" alt="Arquitetura IoT – versão atualizada" width="700"/><br>
  <small style="margin-top: 4px; font-size: 10px;">Fonte: Desenvolvido pelo grupo</small><br>
</div>

O modelo de dados foi estruturado de forma relacional, separando claramente entidades operacionais, dicionários e registros de validação. Essa abordagem permite:

- redução de redundância de dados;
- maior consistência semântica entre peças, categorias e modelos;
- flexibilidade para inclusão de novos códigos de PR ou tipos de peça sem refatorações estruturais.

Tabelas como `dicionario_pr`, `dicionario_pr_valores` e `configuracao_esperada` atuam como camadas de referência, enquanto `validacao_montagem` e `pecas_instaladas` concentram dados transacionais.

### 8.2 Uso de Views Analíticas para Performance

Para evitar cálculos repetitivos e consultas complexas diretamente no Grafana, foram criadas *views* específicas no banco de dados, como:

- `vw_consumo_diario_pr`
- `vw_consumo_media_movel_pr`
- `vw_mix_pr`
- `vw_risco_estoque_pr`

Essas *views* encapsulam regras de negócio e agregações frequentes, permitindo que o dashboard execute consultas mais simples, rápidas e previsíveis. Essa estratégia reduz o tempo de resposta das visualizações e melhora a experiência do usuário.

### 8.3 Indexação e Otimização de Consultas

Foram definidos índices estratégicos nas colunas mais utilizadas em filtros, *joins* e agrupamentos, incluindo:

- chaves de rastreabilidade (`pin`);
- categorias e códigos de peças;
- status de validação;
- timestamps de criação e eventos.

Essa indexação garante eficiência mesmo com crescimento do histórico de dados, evitando degradação significativa de performance ao longo do tempo.

### 8.4 Separação entre Ingestão, Processamento e Visualização

O pipeline de dados segue uma separação clara de responsabilidades:

- **Ingestão**: realizada de forma assíncrona via RabbitMQ, desacoplando o ritmo da linha de produção do processamento analítico;
- **Processamento e validação**: executados no backend, com regras explícitas para comparação entre peças esperadas e instaladas;
- **Visualização**: restrita à leitura de dados consolidados e validados.

Essa separação reduz acoplamento, facilita manutenção e permite escalar cada camada de forma independente.

### 8.5 Escalabilidade Horizontal e Evolução do Sistema

A arquitetura suporta evolução incremental sem necessidade de reestruturação completa. Entre as possibilidades de expansão estão:

- aumento do volume de veículos e eventos sem alteração do modelo lógico;
- inclusão de novos tipos de peça ou categorias no dicionário;
- extensão das *views* analíticas para novos indicadores;
- replicação do banco ou particionamento temporal, caso o volume histórico cresça significativamente.

Essas características tornam o dashboard adequado tanto para uso operacional diário quanto para análises históricas de longo prazo.

### 8.6 Confiabilidade e Robustez Operacional

O uso de mensageria assíncrona, validações explícitas de dados e controle de integridade relacional contribui para a robustez do sistema. Mesmo em cenários de pico de eventos ou instabilidade temporária, os dados permanecem consistentes e recuperáveis.

Dessa forma, o dashboard se mantém confiável como ferramenta de monitoramento e apoio à decisão, mesmo em ambientes industriais com alta taxa de geração de dados.


## 9. Manual de Uso

Este manual descreve o uso operacional do dashboard por usuários não técnicos, como operadores, analistas de qualidade e gestores. O objetivo é garantir leitura correta dos dados e exploração segura das informações disponíveis.

### 9.1 Acesso ao Dashboard

O acesso ao dashboard é realizado via navegador web, por meio do ambiente Grafana configurado para leitura dos dados do banco. O usuário não necessita de permissões de escrita, pois todas as interações são restritas à visualização e filtragem de dados.

O dashboard consome dados armazenados em um banco PostgreSQL gerenciado pelo Supabase, atualizados continuamente a partir de eventos de produção ingeridos via mensageria. Para o usuário final, esse fluxo é transparente, garantindo acesso a informações atualizadas sem impacto na operação da linha.


### 9.2 Navegação Geral

O dashboard está organizado por seções temáticas, acessíveis por meio do menu lateral. Cada seção representa uma visão específica do processo produtivo, como consumo, estoque ou qualidade de montagem.

Recomenda-se iniciar a análise pelos indicadores de alto nível e, conforme necessário, avançar para gráficos e tabelas detalhadas.

### 9.3 Utilização dos Filtros e Variáveis

No topo das telas estão disponíveis filtros globais que permitem ajustar o contexto da análise:

- **Modelo do veículo (`model`)**: restringe a visualização a um modelo específico.
- **Tipo de peça (`tipo_peca`)**: alterna entre categorias de componentes, como rodas e bancos.
- **Código de peça (`pr_banco`)**: permite focar a análise em códigos específicos.
- **Período de tempo**: ajustado pelo seletor temporal padrão do Grafana.

Alterações nos filtros são refletidas automaticamente em todos os gráficos e tabelas da tela.

### 9.4 Interpretação das Visualizações

- **KPIs** indicam o estado geral do processo.
- **Gráficos** permitem identificar tendências, concentrações de erro e comportamento por peça ou modelo.
- **Tabelas** exibem registros individuais e devem ser utilizadas para auditoria e investigação de ocorrências específicas.

As cores e legendas seguem padrões visuais consistentes para facilitar a leitura e reduzir ambiguidades.

### 9.5 Boas Práticas de Uso

- Utilizar filtros antes de tirar conclusões a partir de gráficos agregados.
- Evitar interpretações isoladas de curto período sem considerar tendências.
- Utilizar as tabelas apenas quando for necessária investigação detalhada.

O dashboard deve ser utilizado como ferramenta de apoio à decisão, não como fonte única de validação operacional.

## 10. Manual de Manutenção

Este manual descreve os procedimentos técnicos necessários para manutenção, evolução e sustentação do dashboard e de sua arquitetura de dados. Destina-se a desenvolvedores, engenheiros de dados e equipes de TI.

### 10.1 Estrutura de Dados e Dependências

O dashboard depende das seguintes camadas:

- banco de dados relacional com tabelas normalizadas;
- *views* analíticas responsáveis por agregações e regras de negócio;
- pipeline de ingestão assíncrona via mensageria;
- Grafana configurado exclusivamente para leitura.

Qualquer alteração estrutural no banco deve preservar a compatibilidade das *views* utilizadas pelas visualizações.

### 10.2 Inclusão de Novos Códigos ou Tipos de Peça

A inclusão de novos códigos de PR ou categorias deve seguir o fluxo:

1. Inserção no `dicionario_pr`;
2. Inserção dos valores correspondentes em `dicionario_pr_valores`;
3. Atualização da `configuracao_esperada`, quando aplicável;
4. Validação das *views* analíticas afetadas.

Não é necessária modificação nas consultas do dashboard, desde que o padrão de modelagem seja mantido.

### 10.3 Manutenção das Views Analíticas

As *views* são componentes críticos de performance. Alterações devem ser feitas com cautela, observando:

- impacto em tempo de execução;
- compatibilidade com filtros do Grafana;
- consistência dos nomes de colunas.

Sempre que possível, regras de negócio devem ser mantidas nas *views*, e não nas consultas do dashboard.

### 10.4 Monitoramento de Performance

Recomenda-se monitorar periodicamente:

- crescimento das tabelas transacionais;
- tempo médio de execução das *views*;
- uso de índices e planos de execução.

Caso o volume histórico cresça significativamente, podem ser adotadas estratégias como particionamento temporal ou replicação de leitura.

### 10.5 Pipeline de Ingestão e Validação

O consumo de mensagens ocorre de forma assíncrona, garantindo desacoplamento entre produção e persistência. Em caso de falha temporária:

- mensagens não processadas permanecem na fila;
- a consistência é preservada após retomada do serviço;
- não há perda de dados.

Qualquer ajuste no consumidor deve preservar a idempotência das inserções e validações.

### 10.6 Boas Práticas de Evolução

- Não inserir lógica de negócio diretamente no Grafana.
- Manter nomenclatura consistente entre banco e dashboard.
- Versionar alterações estruturais no banco.
- Testar novas *views* isoladamente antes de integrá-las ao dashboard.

Essas práticas garantem estabilidade, previsibilidade e facilidade de manutenção do sistema ao longo do tempo.

## 11. Evidências
## 11. Evidências

Para comprovar a implementação efetiva das funcionalidades descritas neste documento, foi disponibilizado um conjunto de **evidências visuais e audiovisuais** que demonstram o funcionamento real do dashboard refinado.

O material inclui:

- **Vídeo demonstrativo** da solução em execução, evidenciando:
  - uso de filtros globais e variáveis dinâmicas;
  - navegação entre telas e interação progressiva;
  - atualização sincronizada das visualizações;
  - configuração e disparo de alertas;
  - leitura operacional dos principais KPIs.

O vídeo foi disponibilizado por meio de link externo (Google Drive), permitindo a visualização completa do fluxo de uso do dashboard sem dependência do ambiente local de execução.

**Vídeo de Demonstração do Dashboard Refinado**  
[Assistir ao vídeo no Google Drive](https://drive.google.com/file/d/1MbiatRUunJY1OPO0c-VN0U56M9UtSbfV/view?usp=sharing)

[Assistir ao vídeo no YouTube](https://www.youtube.com/watch?v=a1eQZ3jy46M)



As evidências apresentadas garantem a rastreabilidade entre a documentação técnica e a implementação prática, assegurando que todas as funcionalidades descritas foram efetivamente desenvolvidas e testadas.


## 12. Conclusão Estratégica

O dashboard refinado apresentado nesta entrega consolida a evolução da solução de uma ferramenta essencialmente descritiva para um **instrumento estratégico de monitoramento, diagnóstico e apoio à decisão** no contexto da linha de montagem.

A integração entre ingestão IoT, validação automática de montagem, modelagem analítica no banco de dados e visualização interativa no Grafana permitiu transformar eventos operacionais brutos em **informação acionável**, acessível a diferentes perfis de usuário sem comprometer a segurança ou a estabilidade do ambiente produtivo.

Do ponto de vista operacional, o dashboard viabiliza:
- identificação precoce de falhas recorrentes;
- priorização objetiva de peças e categorias críticas;
- avaliação de risco de estoque com base em consumo real;
- rastreabilidade completa entre indicador agregado e evento individual.

Do ponto de vista técnico, a arquitetura adotada garante:
- separação clara entre ingestão, processamento e visualização;
- escalabilidade para aumento de volume de dados e novos indicadores;
- manutenibilidade, com regras de negócio centralizadas fora do painel;
- robustez frente a picos de eventos e uso simultâneo.

Ao incorporar controles avançados, alertas configuráveis, modelagem orientada a performance e documentação completa de uso e manutenção, a solução atende plenamente aos critérios de usabilidade, desempenho e funcionalidades avançadas propostos para esta etapa.

Mais do que um painel visual, o dashboard passa a atuar como **componente ativo do ecossistema IoT**, conectando chão de fábrica, engenharia e gestão por meio de dados confiáveis, consistentes e interpretáveis. Essa característica reforça seu potencial de aplicação em ambientes industriais reais e evidencia a maturidade técnica e estratégica alcançada pela solução ao final desta sprint.

## 13. Referências

<br><a name="ref12">[1]:</a> CISCO. *IoT World Forum Reference Model*. Disponível em: https://www.cisco.com/c/dam/en_us/solutions/trends/iot/docs/iot-reference-model-white-paper.pdf. Acesso em: 15 jan. 2025.

<br><a name="ref11">[2]:</a> FEW, Stephen. *Information Dashboard Design: Displaying Data for At-a-Glance Monitoring*. Burlingame, CA: Analytics Press, 2013.

