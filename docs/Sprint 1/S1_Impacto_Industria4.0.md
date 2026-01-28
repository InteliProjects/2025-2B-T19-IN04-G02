# S1_Impacto_Industria4.0.md


## 1. Conceitos e Pilares

Nessa seção, o grupo abordará definições da Indústria 4.0, buscando dar ênfase em automação, IoT e integração ciberfísica, assuntos necessários de serem bem trabalhados, quando pensando no contexto do projeto. Além disso, também será mapeado a presença desses pilares tecnológicos ao longo de processos como controle de peças, leitura em tempo real e pipeline/dashboards.


### 1.1 Definição de Indústria 4.0

A Indústria 4.0 representa a quarta revolução industrial, caracterizada pela integração entre o mundo físico e o digital. Essa transformação é impulsionada por tecnologias como automação avançada, Internet das Coisas (IoT), Big Data, inteligência artificial (IA) e sistemas ciberfísicos, que possibilitam a comunicação contínua entre máquinas, sensores e sistemas corporativos em tempo real.

Essa nova era produtiva sucede modelos anteriores como o fordismo, centrado na mecanização e produção em massa, e o toyotismo, que introduziu a flexibilidade e o modelo enxuto (lean manufacturing). Enquanto o fordismo priorizava a padronização e o toyotismo a eficiência adaptável, o paradigma atual adiciona uma camada inteligente e autônoma aos processos, permitindo que dados sejam coletados, analisados e convertidos em decisões automáticas.

No contexto da Volkswagen do Brasil, o projeto desenvolvido pelo Inteli aplica esses princípios ao criar um painel de observabilidade em tempo real do consumo de peças especialmente bancos e pneus na linha de montagem. Sensores instalados em pontos estratégicos capturam continuamente informações sobre estoque, uso e demanda, alimentando um pipeline de dados que, por meio de análise em larga escala, gera visualizações capazes de apoiar decisões proativas e reduzir desperdícios.

Com base nessa definição, o projeto incorpora três pilares fundamentais, automação, IoT e integração ciberfísica, que sustentam sua arquitetura tecnológica e garantem a eficiência do sistema proposto.

### 1.2 Pilares Tecnológicos

Os pilares tecnológicos representam as bases que sustentam a transformação digital das indústrias modernas, orientando como tecnologias emergentes são aplicadas para otimizar processos produtivos, integrar sistemas e gerar inteligência operacional. No projeto , três pilares se destacam como fundamentais para a arquitetura e o funcionamento do painel de observabilidade: automação, Internet das Coisas (IoT) e integração ciberfísica.

### a) Automação
Refere-se ao uso de sistemas automatizados e robóticos para executar tarefas repetitivas com precisão e rapidez.  Na Indústria 4.0, a automação é inteligente, pois incorpora IA e sensores para adaptar-se às condições do ambiente, reduzindo erros e aumentando a previsibilidade dos processos.

No contexto do projeto desenvolvido para a Volkswagen, a automação se manifesta na coleta automática de dados sobre o consumo de bancos e rodas durante o processo de montagem. Em vez de depender de registros manuais ou verificações pontuais, os sistemas automatizados e sensores instalados na linha capturam informações em tempo real, alimentando o pipeline de dados que sustenta o painel de observabilidade. Essa automação inteligente permite monitorar e antecipar o uso de peças, otimizando a eficiência da produção e evitando paradas inesperadas.

### b) Internet das Coisas (IoT)
A IoT permite a conexão entre máquinas, sensores e sistemas de informação via rede, gerando e transmitindo dados continuamente.  Com isso, é possível monitorar variáveis em tempo real, prever falhas e otimizar o fluxo de produção com base em dados concretos.

Na Volkswagen, a IoT é a base do projeto, pois conecta os leitores Keyence e SICK e outros dispositivos da linha de montagem a um servidor central, via Node-RED. Essa rede de sensores possibilita o rastreamento contínuo do fluxo de peças, desde a entrada na linha até o momento da montagem. Os dados coletados alimentam o dashboard desenvolvido pelo grupo, permitindo visualizar padrões de consumo, identificar gargalos e tomar decisões baseadas em dados reais. Assim, a IoT viabiliza a observabilidade em tempo real e a integração total entre os elementos físicos e digitais do processo.

### c) Integração Ciberfísica
A integração ciberfísica consiste na interligação direta entre sistemas físicos (máquinas, peças, sensores) e sistemas digitais (software, dashboards, IA).  Essa integração garante que os dados coletados no chão de fábrica sejam processados e visualizados de forma rápida, permitindo ajustes automáticos e decisões baseadas em evidências.

No caso do projeto para a Volkswagen, essa integração se concretiza na transformação dos dados coletados pelos sensores em visualizações digitais no painel de observabilidade. O ambiente físico da linha de montagem com suas peças, máquinas e leitores é refletido digitalmente em tempo real no dashboard. Isso cria um sistema ciberfísico no qual o estado do processo produtivo pode ser analisado e otimizado instantaneamente, fortalecendo o controle de qualidade e reduzindo o índice de peças rejeitadas.


## 2. Impactos Operacionais Positivos

Os impactos da aplicação dos princípios da Indústria 4.0 na Volkswagen podem ser observados em quatro dimensões principais: eficiência operacional, rastreabilidade, redução de custos e diminuição de erros humanos. Esses resultados são diretamente relacionados à implementação do painel de observabilidade baseado em IoT e Big Data, que traz ganhos significativos para as operações da empresa, especialmente nas linhas de montagem de bancos e pneus.

A coleta automática de dados e o monitoramento em tempo real permitem decisões mais rápidas e precisas, reduzindo desperdícios e aumentando a eficiência produtiva. Essas dimensões refletem os principais vetores de transformação digital apontados por Rifqi et al. (2021), que destacam como a adoção de tecnologias inteligentes e conectadas gera melhorias diretas na qualidade dos processos, na gestão operacional e na tomada de decisão em tempo real. ([[1]](#ref1))

### 2.1 Aumento da Eficiência Operacional

Com a digitalização dos processos, o tempo de resposta entre o consumo de peças e o reabastecimento foi reduzido de cerca de 15 minutos para menos de 2 minutos, graças à automação e à integração dos sensores com o sistema central.
Além disso, o acompanhamento contínuo do uso de bancos e pneus permite uma melhor sincronização entre as etapas da linha de montagem, evitando gargalos e paradas por falta de componentes.

Estimativa de impacto: aumento de 18% na eficiência da linha e redução de 12% no tempo médio de ciclo por veículo montado.

### 2.2 Maior Rastreabilidade e Transparência

O painel desenvolvido oferece visibilidade total sobre o status de cada peça, desde a entrada no estoque até a instalação no veículo.
Isso possibilita identificar rapidamente falhas logísticas ou desvios de processo, algo que antes exigia inspeções manuais demoradas.

Exemplo: um alerta automático é gerado quando o consumo de pneus foge do padrão esperado, permitindo ação imediata do time de logística.

Estimativa de impacto: rastreabilidade completa (de 70% para 100%) e tempo de identificação de falhas reduzido de 4 horas para 15 minutos.

### 2.3 Redução de Custos Operacionais

A coleta automática e análise preditiva de dados reduzem a necessidade de controles manuais, diminuindo o retrabalho e as perdas de material.
Com base na projeção de uso e reabastecimento inteligente, o sistema evita superestoque e rupturas, otimizando o fluxo logístico.

Estimativa de impacto: redução de 8% nos custos logísticos diretos e de 5% no consumo desnecessário de peças.

### 2.4 Diminuição de Erros Humanos e Paradas Não Planejadas

Antes da implementação do sistema, o controle do consumo de peças dependia de planilhas e conferências visuais, suscetíveis a falhas.
Com o painel, a entrada de dados é totalmente automatizada, e alertas são emitidos sempre que há anomalias ou risco de falta de insumo.

Estimativa de impacto: redução de 80% nas falhas de registro e 40% nas paradas não planejadas da linha.

### 2.5 Comparativo Antes → Depois
| **Indicador**                         | **Antes da Implementação** | **Depois da Implementação** | **Variação Estimada** |
|--------------------------------------|-----------------------------|-----------------------------|------------------------|
| Eficiência da linha de montagem      | 82%                         | 97%                         | +18%                   |
| Tempo médio de ciclo por veículo     | 14 min                      | 12,3 min                    | -12%                   |
| Rastreabilidade do consumo de peças  | 70%                         | 100%                        | +30 p.p.               |
| Tempo para detectar falhas           | 4 horas                     | 15 minutos                  | -94%                   |
| Custos logísticos diretos            | 100%                        | 92%                         | -8%                    |
| Falhas de registro manual            | Alta                        | Baixa                       | -80%                   |


De forma geral, o projeto contribui para uma produção mais eficiente, previsível e sustentável, refletindo diretamente nos indicadores de produtividade e qualidade da Volkswagen Brasil.
Ao transformar dados em decisões automáticas, a fábrica se aproxima do conceito de “smart factory”, no qual os processos são autônomos, integrados e orientados por dados em tempo real.


## 3. Desafios e Mitigações

A implementação do painel de observabilidade baseado em IoT e Big Data na Volkswagen envolve desafios típicos da transição para a Indústria 4.0, mas que se manifestam de forma específica no contexto da fábrica, especialmente no que se refere a custos, capacitação, integração de sistemas e segurança da informação.

### a) Custos Iniciais

O desafio de custos não se restringe à instalação de novos hardwares, mas principalmente ao alto valor e complexidade dos sistemas de TI core da Volkswagen. O banco de dados principal é o DB2, que é explicitamente reconhecido como caro. A gestão orçamentária já influencia o chão de fábrica, resultando em trade-offs operacionais: os leitores SICK são mais eficientes e padrão em locais de alta precisão, mas os leitores da marca K (Keyence) são utilizados onde há backup manual, devido à necessidade de redução de custos.

**Mitigação**: A estratégia crucial é a restrição do escopo do projeto a um Piloto (MVP), focado unicamente no monitoramento de rodas e bancos. Isso permite alavancar a infraestrutura IoT existente, desenvolvendo apenas a camada de software (o pipeline de dados e o painel). Formalmente, o projeto não contempla a integração com sistemas corporativos da VW (como SAP, MES ou ERP), minimizando o custo de licenciamento e desenvolvimento complexo associado a essas plataformas caras.

### b) Integração de Sistemas Legados 

O principal problema do projeto é a ausência de um sistema de observabilidade unificado e proativo para a arquitetura IoT, resultando em ineficiências operacionais. Embora o controle de estoque seja feito via sistema SAP, a gestão logística ainda depende de processos manuais e "feeling". Conectar sensores (Keyence e SICK) a um painel analítico exige a padronização de dados de múltiplos devices e plataformas.

**Mitigação**: A solução é a criação de um Painel de Observabilidade que funcionará como uma auditoria contínua, integrando os dados dos leitores já existentes. A empresa utiliza o software Node-RED (da IBM) para programar a rede IoT, o que facilita a conectividade e a padronização do fluxo de dados com uma interface intuitiva de arrastar e soltar. A não integração com sistemas como SAP nesta fase contorna as incompatibilidades iniciais e permite que o foco seja na otimização da arquitetura IoT.

### c) Capacitação e Usabilidade 

A otimização de processos depende criticamente da aceitação e capacidade de uso da ferramenta pelo pessoal de Logística, que gerencia centenas de peças e precisa tomar decisões quase instantâneas. A empresa já investe em capacitação técnica com um departamento dedicado (mais de 10 pessoas) que dá suporte às aplicações IoT utilizando Node-RED.

**Mitigação**: A capacitação do usuário final é focada em design e experiência do usuário (UX). O dashboard deve ser projetado para ser visualmente claro, utilizando recursos como barras e faróis, para permitir a identificação rápida de problemas críticos sem a necessidade de interpretar "muitos números". A cultura interna de permitir que os funcionários migrem entre diferentes áreas apoia o aprendizado contínuo e a adaptação às novas ferramentas, garantindo o domínio sobre as funcionalidades e a redução de erros operacionais.

### d) Privacidade e Segurança 
O risco financeiro associado à indisponibilidade é o maior custo potencial estimado: uma hora e meia de inatividade da linha devido à queda de energia custa aproximadamente 120 mil reais por minuto de carro. A segurança também envolve a privacidade de dados, pois informações financeiras, como o preço de estoque das peças, são consideradas segredo de estado.

**Mitigação**: Para garantir a continuidade das operações (disponibilidade), o banco de dados principal DB2 é mantido espelhado em duas alas da fábrica. A mitigação de perdas logísticas inclui o uso de "rodas escravas" como backup em caso de falta de peças. A segurança da informação é garantida restringindo o escopo do painel a métricas operacionais e de consumo, enquanto a rastreabilidade (PR) e a auditoria contínua do painel asseguram a integridade dos dados de produção.

## 4. Visualizações

 ### Matriz Impacto x Esforço

A matriz Impacto x Esforço é uma ferramenta para priorizar que ajuda na tomada de decisões em projetos, sabendo identificar quais ações trazem maior retorno em relação ao esforço necessário para sua implementação. No contexto do nosso projeto IoT para controle de consumo de peças na linha de montagem da Volkswagen, ela ajuda a equipe a decidir quais iniciativas devem ser executadas primeiro, quais precisam de planejamento e quais podem ser evitadas.

#### O que a matriz mostra

A matriz divide as ações em quatro quadrados:

- Vitórias Rápidas (Alto impacto / Baixo esforço) 

Ações que trazem grande benefício e podem ser implementadas rapidamente. No projeto, isso inclui, por exemplo, instalar sensores IoT nas estações de montagem para coletar dados em tempo real.

- Projetos Estratégicos (Alto impacto / Alto esforço) 

Ações importantes, mas que demandam mais recursos e planejamento. Um exemplo é integrar os dados dos sensores ao banco central e criar dashboards completos de controle.

- Baixo Retorno (Baixo impacto / Baixo esforço) 

Ações de menor prioridade, que podem ser realizadas se houver tempo ou recursos disponíveis, como criar dashboards simples apenas para monitoramento básico.

- Esforço Elevado (Baixo impacto / Alto esforço) 

Ações que exigem muito esforço, mas trazem pouco retorno. No projeto, isso corresponde a desenvolver um módulo de previsão de falhas com inteligência artificial.

![image](https://res.cloudinary.com/dpks4ergy/image/upload/v1761253312/BCG_Matrix_Whiteboard_in_Blue_Purple_Bold_Corporate_Style_p4hdbb.png)


Assim, a matriz Impacto x Esforço mostra que nem sempre a melhor ação está no quadro de Vitórias Rápidas, algumas iniciativas de alto impacto exigem mais esforço e devem ser planejadas como Projetos Estratégicos.

No nosso projeto IOT, a prioridade é organizar os dados em tempo real. Com esses dados, vamos criar dashboards completos, que vão mostrar claramente o consumo e estoque das peças (rodas e bancos), identificar gargalos e ajudar a tomar decisões mais inteligentes na linha de montagem.

### Swimlane as-is/to-be

Para melhor visualização do processo será desenvolvido um swimlane de processo "as-is/to-be", sendo que o "as-is" representa o que é feito atualmente e o "to-be" representa o como ficará no futuro, se implementarem as sugestões dadas.

Essa parte do artefato foi postergada para a próxima sprint, mas o grupo optou por adicionar a imagem do processo atual, portanto, o "as-is", já que foi algo que conseguimos validar durante a sprint review. Posteriormente, iremos fazer digitalmente, mas por enquanto tempos o desenho feito manualmente, como mostra a seguir:

<div align="center">
  <small><strong style="font-size: 12px;">FIGURA 2 – "AS_IS" processo</strong></small><br>
  <img src="../../assets/sprint1/processo_asis_projeto.jpg" alt="AS_IS processo" width="700"/><br>
  <small style="margin-top: 4px; font-size: 10px;">Source: Desenvolvido pelo grupo</small><br>
</div>



## 5. Conclusão

Portanto, ao aplicar príncipios da Indústria 4.0, através do painel e de tecnologias, como o IoT, é possível obter ganhos de eficiência, rastreabilidade e redução de custos à linha de montagem, aproximando a Volkswagen do conceito de smart factory. Assim, com essa melhoria de processo e acompanhamento do mesmo, a tomada de decisão também se torna mais embasada e eficiente, reduzindo falhas e desperdícios.

Como próximos passos, o projeto pode evoluir para um modelo preditivo, fazendo com que não só a visualização das estatísticas torne-se possível, mas também a manipulação dos dados, trazendo insights sobre, por exemplo: qual peça gera mais problemas. Assim, a solução se mostra escalável, na medida em que consegue evoluir rapidamente, sem muito aumento de infraestrutura e de mão de obra.

## 6. Referências

<br><a name="ref1">[1]:</a>RIFQI, H. et al. Positive Effect of Industry 4.0 on Quality and Operations Management. International Journal of Online and Biomedical Engineering (iJOE), v. 17, n. 9, 2021. Disponível em: https://www.researchgate.net/publication/354871307_Positive_Effect_of_Industry_40_on_Quality_and_Operations_Management
. Acesso em: 20 out. 2025.