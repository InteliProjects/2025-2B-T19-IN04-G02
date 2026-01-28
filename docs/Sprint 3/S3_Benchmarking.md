# S1_Benchmarking.md


### Objetivo 
&emsp; A análise de benchmarking compara a arquitetura IoT atual da Volkswagen com práticas da Indústria 4.0 em montadoras líderes. O objetivo é identificar tecnologias, KPIs e estratégias eficazes de observabilidade e controle de peças, tomando casos como RFID e telemetria, por exemplo, como referência para orientar melhorias na eficiência e na arquitetura do sistema.

### 1. Contexto do Projeto
&emsp; A Volkswagen do Brasil enfrenta desafios pela falta de um sistema unificado de observabilidade em sua arquitetura IoT, o que dificulta o controle de consumo de peças e a detecção de gargalos na produção. O ambiente técnico utiliza sensores e leitores Keyence e SICK, integrados via Node-RED para coleta e tratamento dos dados. Com base nisso, o projeto propõe dashboards interativos que monitorem estoque, consumo e previsão de demanda, aumentando a eficiência e apoiando decisões operacionais.


### 2. Caso(s) de Referência

&emsp; A busca por casos de referência é de extrema importância para identificar o que as outras montadoras líderes do mercado estão fazendo e que a Volkswagen não está, deixando uma abertura para se inspirar nessas. Assim, foram encontradas práticas interessantes em três montadoras, sendo essas: BMW, Mercedes-Benz e Audi.

#### Soluções com inteligência artificial e sensores para controle de qualidade

&emsp; A **BMW** implementou o denominado "Car2X", recurso baseado em nuvem que permite o veículo se autoanalisar, comunicar com o sistema de produção durante o processo de montagem e ainda documentar as mensagens importantes. O objetivo disso é diminuir o retrabalho, já que o veículo consegue comparar o status de montagem pretendido com o real, promovendo correções de erros mais rápidas.

&emsp; Além disso, a BMW também implementou o "AIQX", que utiliza tecnologia de sensores e IA para automatizar processos de qualidade, instalando câmeras, sensores, mas também um sistema de análise acústica, que identifica ruídos nos veículos e analisa, por meio destes, se tem algo errado antes de entregar ao cliente final. ([[1]](#ref1))

&emsp; Ambas as soluções implementadas pela BMW seriam de grande ajuda de verificação de qualidade no processo de montagem da Volkswagen, que só ocorrre no G700, além de serem muito inovadoras, dando um espaço maior para escalabilidade do processo. Mas, ao pensar sobre a implementação dessas, o processo se torna um pouco mais complicado, o que também deve ser levado em conta. Assim, no escopo desse projeto, o grupo não acredita que a implementação dessas soluções faça sentido, mas seria interessante considerar como próximos passos.


#### Soluções baseadas em RF e etiquetas inteligentes

&emsp; A **Mercedes-Benz**, por sua vez, implementou uma solução um pouco mais simples, que se assemelha bastante a da Volkswagen, mas que torna o processo mais eficiente e prático. Eles adotaram etiquetas eletrônicas (ESL), ou seja, passaram a usar a tecnologia RF, tornando possível a automação da contagem e reposição das peças. Além disso, essas estavam previstas para piscaram uma luz de LED colorida, caso houvesse alguma situação fora do comum, alertando os funcionários sobre a possível discrepância. ([[2]](#ref2))

&emsp; Com isso, além de trazerem benefícios voltados a sustentabilidade para suas fábricas (já que as etiquetas não são mais de papel), também conseguiram criar uma produção mais segura, por ter alertas rápidos e visuais, fazendo com que qualquer erro seja percebido rapidamente. Isso poderia ser visto como um ótimo "espelho" para a Volkswagen, pois esta já usa códigos de barras para identificação dos veículos, uma solução similar, com o mesmo objetivo, mas que seria melhorada, caso alterada para essas etiquetas eletrônicas. 


#### Aplicações de IA no suporte ao trabalho humano

&emsp; Já a **Audi** está realizando testes no laboratório Fraunhofer, aplicando IA, sensores e robôs móveis para apoiar o trabalho humano. Assim, os testes estão sendo realizados da seguinte maneira: os funcionários estão usando óculos inteligentes com camêras infravermelhas, que analisam para onde estão olhando e o esforço mental envolvido nas tarefas, podendo assim, identificar os pontos de maior complicação do processo de montagem. ([[3]](#ref3))

&emsp; Considerando o escopo do projeto, o grupo não considera esse teste essencial para a Volkswagen, além de que podem haver problemas com a maneira que os dados serão usados, dependendo de como for feita a governança deles. Isso porque, se usarem a análise do esforço mental para ver  quanto os funcionários estão se dedicando 100% do tempo, ao invés de usarem na forma como estava previsto, que é para encontrar os pontos críticos do processo, significaria uma falta de ética e transparência no uso das informações. 

#### Aplicativos IoT e Alertas em Tempo Real

&emsp; A **Audi** apresenta uma prática que pode ser vista positivamente, para o nosso projeto. Esta em questão, seria um aplicativo IoT móvel que envia notificações por push quando ocorrem anomalias ([[4]](#ref4)). Esse se faz muito interessante para a Volkswagen, pois poderia ser uma das formas de abordar o dashboard, para que seja mais eficaz. Além disso, seria escalável, pois poderia levar à alterações no futuro do aplicativo, que autonomizem ainda mais o processo, facilitando e otimizando a tomada de decisão, por meio da criação, por exemplo, de uma forma de "alerta" para possíveis problemas que devem ser resolvidos imediatamente.

## 3. KPIs e Comparação Crítica

### 3.1 Benchmark da Indústria 

Os KPI definidos também são utilizados na indústria automotiva, especialmente nas linhas de montagem e integração de componentes. Alguns exemplos de como essas métricas são aplicadas no setor:

 **Custo Operacional:** A Toyota utiliza métricas de custo por unidade montada como parte de seu sistema(Lean Manufacturing), buscando reduzir desperdícios de materiais e tempo de operação. Estudos indicam que montadoras adotam práticas de custo unitário para melhoria contínua (LEAN ENTERPRISE INSTITUTE, 2019).

 **Eficiência de Montagem:** O setor automotivo mede eficiência pela proporção de montagens concluídas sem retrabalho. Plantas atingem entre 85% e 90% de eficiência (SHOPLOGIX, 2025).

 **Tempo de Montagem:** Benchmarks industriais apontam que a instalação de componentes em veículos leva de 3 a 6 minutos por carro, dependendo do nível da planta da empresa

**Rastreabilidade:** Em montadoras modernas, sistemas digitais de rastreabilidade monitoram a origem de cada peça. No modelo de Condomínio Industrial, não precisa desse controle já que os fornecedores são fixos e certificados (DIGIKEY, 2023).



### 3.2 Definição dos KPI do Projeto

| **KPI**                    | **Definição**                                                   | **Como será medido no projeto**                                                      | **Meta do Projeto**                                                                                    |
| -------------------------- | --------------------------------------------------------------- | ------------------------------------------------------------------------------------ | ------------------------------------------------------------------------------------------------------ |
| **Custo Operacional**      | Valor total gasto para a montagem de rodas e bancos.            | Soma dos custos de materiais, energia e não de obra.                                 | Reduzir os custos em 10% com melhor controle e planejamento.                                       |
| **Eficiência de Montagem** | Proporção de montagens realizadas dentro do tempo esperado.     | % de montagens concluídas sem retrabalho ou atraso.                                  | Atender o nível de eficiência de 85%.                                                              |
| **Tempo de Montagem**      | Tempo necessário para instalar as rodas e bancos em um veículo. | Medição do intervalo entre o início e o fim da montagem dos bancos e rodas.                             | Reduzir o tempo médio de montagem para 5 minutos por veículo.                                      |
| **Rastreabilidade**        | Capacidade de verificar a origem das peças montadas.            | Não será medida numericamente, mas por análise dos fornecedores e origens das peças. | Manter o controle de itens de estoque por fornecedor, usando a estrutura de Condomínio Industrial. |

### 3.3 Comparação Projeto × Indústria 

| **KPI**                    | **Benchmark da Indústria**                                           | **Meta do Projeto**                               | **Comparação**                                                              |
| -------------------------- | -------------------------------------------------------------------- | ------------------------------------------------- | --------------------------------------------------------------------------------------- |
| **Custo Operacional**      | Redução contínua com base em Lean Manufacturing e custo por unidade. | Reduzir custos em 10% do considerado a partir da matriz*.                        | Meta alinhada ao padrão da indústria e foi adaptado para o nosso projeto.          |
| **Eficiência de Montagem** | 85–90% de montagens corretas sem retrabalho.                     | Atender o nível de 85%*.                       | Valor correto com as indústrias, adaptado ao nosso projeto.  |
| **Tempo de Montagem**      | 3–6 minutos por carro para rodas e bancos.                       | Reduzir para 3-5 minutos*.                       | Segue o padrão das melhores empresas do setor, buscando um processo mais organizado. |
| **Rastreabilidade**        | Rastreio digital completo de fornecedores e peças.                   | Controle de estoque por fornecedor no condomínio. | Estratégia para a estrutura do modelo de Condomínio Industrial.    |

Notas:* = Dados não obtidos antes do fechamento desta sprint 3.


### 3.4 Análise Crítica

* **Custo Operacional:** A meta de 10% de redução é viável e alinhada ao sistema Lean, mas precisa ter um controle de materiais e energia.
* **Eficiência de Montagem:** O objetivo de 85% corresponde as médias industriais e depende de padronização e monitoramento de desempenho.
* **Tempo de Montagem:** A meta de 5 minutos por veículo é compatível com o benchmark e pode ser alcançado usando sensores IoT e otimização de fluxo.
* **Rastreabilidade:** A opção por controle de estoque por fornecedor é coerente com o modelo do Condomínio Industrial, fazendo ser confiável e  sem precisar de rastreamento de cada item.


### 4. Lições Aprendidas e Melhorias


&emsp; Considerando o que o grupo analisou que as outras empresas líderes estão fazendo no mercado, foi percebido que algumas práticas da Volkswagen poderiam ser melhoradas, principalmente quando se tratando da verificação de qualidade na linha de montagem. Apesar de que os aprendizados que abordaremos aqui, em sua maioria, não abrangem o escopo do nosso projeto, deixaremos aqui como sugestões a serem consideradas pelo time da Volkswagen, sempre indicando quando se tratam de inspirações diretas dos casos analisados ou de possíveis evoluções futuras.

&emsp; Primeiramente, para entender a importância de cada um dos aprendizados que serão citados aqui, vale olhar mais a fundo para o processo da Volkswagen atual. Este, por mais que apresente sensores ao longo da linha de montagem, para identificação da localização dos carros e otimização do envio das peças, não faz uma avaliação do estado em que o carro se encontra. Isso significa que o único momento formal que ocorre a checagem de qualidade é ao final, quando o carro chega no G700, diferentemente do observado no caso da BMW, que adota a validação contínua do estado do veículo ao longo da linha.

&emsp; Claramente, ao analisar os processos das montadoras citadas nos casos de referência, torna-se perceptível que existe uma preocupação maior nesse quesito. Um exemplo é o uso das etiquetas eletrônicas, aprendizado extraído do caso da Mercedes-Benz, que praticamente não mudaria o sistema atual, mas traria maior sustentabilidade, grande tendência na contemporaneidade, além de melhorar a rastreabilidade e a resposta a desvios em tempo real. Além disso, o sistema de identificação de ruídos dentro do carro e o sistema de câmeras para analisar o carro da frente, observados nas soluções da BMW, também podem fazer muito sentido para atuar com medidas corretivas o quanto antes, evitando maiores problemas e retrabalhos na linha de montagem, sendo entendidos, contudo, como evoluções de longo prazo fora do escopo do MVP.

&emsp; Por último, o que se mostra mais coerente com o momento atual vivido pela Volkswagen é a implementação de um aplicativo móvel IoT, inspirado na prática observada no caso da Audi. Dessa forma, a empresa teria acesso mais fácil às informações, que poderiam ser utilizadas tanto para a tomada de decisões rápidas quanto para a identificação e correção de pequenos problemas recorrentes que antes passavam despercebidos, configurando o aprendizado mais diretamente transferível ao MVP de dashboards e observabilidade. Para a implementação desse aplicativo, poderia ser mantida a mesma forma de comunicação já utilizada pela empresa, majoritariamente via MQTT e HTTP.

### 5. Visualizações

&emsp; O quadro "dores → práticas → ganhos" que é mostrado a seguir, tem por obejtivo organizar os principais desafios identificados (“dores”), as soluções aplicadas (“práticas”) e os resultados esperados (“ganhos”). Ele resume, de forma visual e objetiva, como cada problema é tratado no projeto, usando o aplicativo desenvolvido pela Audi como uma das principais referências para o projeto.

| Dores | Práticas  | Ganhos |
|----------|----------|----------|
| Dificuldade de visualizar dados do DB2 em tempo real   | Dashboard em tempo real com métricas de maior necessidade | Decisões rápidas e redução de tempo de resposta |
| Falta de visibilidade clara sobre anomalias na linha de montagem | Alertas instantâneos baseados em regras e thresholds | Prevenção de falhas e diminuição de retrabalho | 
Dificuldade em interpretar padrões de produção e estoque | Gráficos, tendências e análises históricas | Planejamento mais assertivo e melhor uso de estoque |
Dificuldade em justificar melhorias ou investimentos  | Relatórios com evidências visuais | Suporte sólido para decisões estratégicas e auditorias |

&emsp; O quadro deixa claro os pontos que mais atrapalham o processo, como a falta de visibilidade dos dados e a dificuldade de entender padrões. Com dashboards, alertas e gráficos, esses problemas passam a ser vistos de forma rápida e prática. Isso ajuda a tomar decisões melhores e deixar a operação mais organizada e eficiente.


### 6. Conclusão 
A análise do benchmarking permitiu identificar práticas consolidadas na Indústria, oferecendo uma visão clara de como montadoras estruturam seus sistemas de observabilidade, rastreabilidade e tomada de decisão. Com base nesses aprendizados, a solução proposta pelo grupo é desenvolver um dashboard IoT, que vai integrar dados de sensores, leitores e sistemas internos para gerar visibilidade em tempo real do consumo de peças, fluxo de montagem e situação operacional. O objetivo central dessa solução é fornecer informações confiáveis e imediatas, reduzindo problemas e fazendo ter decisões rápidas 

Nesse contexto, o KPI de Eficiência de Montagem foi conectado a solução, ao acompanhar em tempo real, o percentual de montagens concluídas dentro do tempo previsto, o dashboard contribui para a meta de atingir 85% de eficiência, alinhada as práticas observadas na indústria. Também foram definidos outros KPIs, como Custo Operacional, Tempo de Montagem e Rastreabilidade. No entanto, um fator limitante importante desta sprint é que ainda não foi possível validar esses indicadores, já que os dados necessários não estavam disponíveis. A validação ficará para a próxima etapa, quando tivermos esses dados 

Outro ponto relevante é que a solução atual ainda está em estágio de MVP, com escopo reduzido e foco nas funcionalidades essenciais. Para que o dashboard evolua até ser aplicado na Volkswagen, será necessário aumentar sua maturidade técnica, ampliar integrações com sistemas internos e aprimorar os mecanismos de alerta e análise automatizada. As práticas observadas em empresas como BMW, Audi e Mercedes-Benz reforçam que soluções robustas de IOT exigem forte governança de dados e mecanismos de confiança,  aspectos que deverão orientar a evolução do projeto

De forma geral, o benchmarking ajudou na tomada de decisões técnicas e estratégicas, além de apontar os próximos passos para o amadurecimento da solução. O dashboard representa o começo de uma arquitetura IOT mais eficiente e alinhada as necessidades operacionais da indústria

### 7. Referências
<br><a name="ref1">[1]:</a> BMW GROUP. How AI is revolutionising production. Disponível em: https://www.bmwgroup.com/en/news/general/2023/aiqx.html
. Acesso em: 20 out. 2025.

<br><a name="ref2">[2]:</a> BUSINESS PLAN KIT. KPIs for Automotive Parts Manufacturing. 2025. Disponível em: https://businessplankit.com/blogs/kpis/automotive-parts-manufacturing
. Acesso em: 12 nov. 2025.

<br><a name="ref3">[3]:</a> DIGIKEY ELECTRONICS. Why traceability is key for automotive manufacturing. Thief River Falls, MN, 2023. Disponível em: https://www.digikey.tw/en/articles/why-traceability-is-key-for-automotive-manufacturing
. Acesso em: 12 nov. 2025.

<br><a name="ref4">[4]:</a> KNAUF INDUSTRIES. Quais são as aplicações da Internet das Coisas na indústria automotiva? 19 maio 2023. Disponível em: https://knaufautomotive.com/pt-br/quais-sao-as-aplicacoes-da-internet-das-coisas-na-industria-automotiva/
. Acesso em: 20 out. 2025.

<br><a name="ref5">[5]:</a> LEAN ENTERPRISE INSTITUTE. Profit and cost at Toyota. 2019. Disponível em: https://www.lean.org/the-lean-post/articles/profit-and-cost-at-toyota/
. Acesso em: 12 nov. 2025.

<br><a name="ref6">[6]:</a> NICÁCIO, Rafael. Audi e Fraunhofer exploram o futuro da logística automotiva com IA e robótica. Fipe Carros, 2 jun. 2025. Disponível em: https://portaln10.com.br/fipecarros/audi-e-fraunhofer-exploram-o-futuro-da-logistica-automotiva-com-ia-e-robotica/
. Acesso em: 20 out. 2025.

<br><a name="ref7">[7]:</a> OXMAINT. Overall equipment effectiveness (OEE) and productivity. 2024. Disponível em: https://oxmaint.com/blog/post/overall-equipment-effectiveness-oee-productivity
. Acesso em: 12 nov. 2025.

<br><a name="ref8">[8]:</a> PINNA, Marcia. Mercedes-Benz aplica IoT na montagem de caminhões. Transporte Moderno, 2 fev. 2023. Atualizado em 8 fev. 2023. Disponível em: https://transportemoderno.com.br/2023/02/02/mercedes-benz-aplica-iot-na-montagem-de-caminhoes/
. Acesso em: 20 out. 2025.

<br><a name="ref9">[9]:</a> SHOPLOGIX. Automotive industry benchmarks: key manufacturing metrics. 2025. Disponível em: https://shoplogix.com/automotive-industry-benchmarks
. Acesso em: 12 nov. 2025.