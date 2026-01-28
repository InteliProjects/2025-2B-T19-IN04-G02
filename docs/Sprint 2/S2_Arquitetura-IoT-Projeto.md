# Arquitetura IoT – Projeto Volkswagen

## 1. Arquitetura IoT
&emsp; A arquitetura IoT é formada por um conjunto de componentes que atuam de forma integrada para coletar, transmitir e analisar dados em tempo real <sup><a href="#ref7">7</a></sup>, tornando possível transformar informações operacionais em decisões inteligentes. Ao conectar sensores, gateways e serviços em nuvem, essa estrutura permite monitorar processos, antecipar falhas e otimizar recursos.<sup><a href="#ref11">11</a></sup>

### 1.1 Componentes Principais

#### 1.1.1. Sensores e atuadores
&emsp; Os elementos de campo são compostos por sensores industriais e dispositivos de controle que realizam medições e interações em tempo real nas linhas produtivas.Esses dispositivos estão conectados a controladores lógicos programáveis (PLCs), que atuam como intermediários entre o processo físico e o sistema FIS-IoT.

&emsp; Os sensores instalados nas linhas de montagem de rodas e montagem de bancos realizam a aquisição contínua de dados físicos e de processo. A seguir, sensores utilizados:

- Sensores de torque, vibração, temperatura, pressão e presença, utilizados para monitorar parâmetros de montagem e teste de componentes.
- Sensores ópticos KEYENCE, empregados na detecção de posição e medições dimensionais, além de leitores para rastreabilidade de peças.
- Sistemas SIC, responsáveis pela gravação de códigos em componentes metálicos e pela identificação de lotes de produção.
- Câmeras e antenas RFID, utilizadas para identificação automática de peças e veículos.
- CLPs industriais, que coletam e enviam os dados ao gateway IoT.

&emsp; Os atuadores controlam os dispositivos físicos que executam ações sobre o processo. No projeto da Volkswagen, são aplicados:
- Dispositivos pneumáticos e hidráulicos para fixação ou movimentação de peças.
- Equipamentos de torque eletrônico usados na montagem.
- Relés e acionamentos elétricos empregados nos testes de qualidade.

&emsp; Esses atuadores estão sob o controle direto dos PLCs da planta, que concentram a lógica de operação.

#### 1.1.2. Camadas de conectividade e protocolos

&emsp; No cenário atual, a comunicação entre o chão de fábrica e o ambiente corporativo é feita através de uma camada de conectividade padronizada, operada pelo FIS-IoT. Essa camada é responsável por receber dados de controladores e dispositivos industriais, traduzi-los para o formato corporativo da Volkswagen e enviá-los aos sistemas FIS.

**Gateway FIS-IoT**: O gateway FIS-IoT atua como o elo entre o ambiente de produção (OT) e o sistema de informação corporativo (IT).
Ele se comunica diretamente com os controladores das linhas de montagem e dispositivos como câmeras e antenas, realizando:

- Leitura dos dados de processo (como status, medições ou códigos).
- Padronização e conversão dos formatos locais para o modelo de dados FIS.
- Envio dos dados ao FIS-eQS, onde são registrados resultados, defeitos e status de qualidade.
- Retenção temporária de dados (buffer local) em caso de falhas de rede, garantindo que nada seja perdido.

**Protocolos de comunicação**: O FIS-IoT suporta diferentes protocolos industriais e de rede, permitindo que diversos modelos de controladores e dispositivos se conectem de forma compatível.

- TCP (Transmission Control Protocol): é o canal base de comunicação entre os dispositivos industriais e o sistema FIS-IoT.
Garante a troca de dados estável e contínua, sendo usado para transferir medições, códigos e estados de processo.
- MQTT (Message Queuing Telemetry Transport): protocolo leve de mensageria, utilizado para enviar dados de forma eficiente e assíncrona.
É aplicado em situações onde há grande volume de dados de sensores ou necessidade de atualização rápida.
- REST (Representational State Transfer): interface usada pelo gateway para comunicação via requisições HTTP.
Permite que os dados processados sejam enviados ou consultados pelo FIS-eQS em formato padronizado (geralmente JSON).
- OPC (Open Platform Communications): utilizado para integrar equipamentos industriais de diferentes fabricantes.
O OPC permite que controladores e sistemas troquem dados sem depender de interfaces proprietárias.
- DB Reader (Database Reader): mecanismo usado para ler informações diretamente de bancos de dados locais de controladores ou aplicações, quando a comunicação direta via rede não está disponível.

&emsp; Essa camada de conectividade é a base da arquitetura atual: ela garante que o fluxo de dados, desde o sensor até o sistema FIS global, ocorra de forma segura, contínua e rastreável, mesmo nas estações ainda em fase de integração.

&emsp; Para justificar tecnicamente a escolha dos protocolos e da arquitetura de integração adotada, é necessário considerar a volumetria de dados gerada pela linha de montagem. A estimativa de eventos, frequência de mensagens e tamanho médio de payload permite avaliar a adequação do uso de MQTT, REST e TCP/IP, garantindo que o sistema suporte o volume operacional sem degradação de desempenho.

| Métrica                        | Estimativa operacional     |
| ------------------------------ | -------------------------- |
| Estações monitoradas por linha | 20–30                      |
| Sensores por estação           | 5–10                       |
| Eventos por sensor             | 1 a 5 msg/s                |
| Eventos por estação            | ~20 msg/s                  |
| Mensagens totais por linha     | ~600 msg/s                 |
| Payload médio por mensagem     | 0,5–1 KB                   |
| Throughput estimado            | ~600 KB/s                  |
| Pico diário estimado           | ~50 milhões de eventos/dia |


&emsp; Com base nessa volumetria, o uso do MQTT se mostra adequado para a transmissão contínua de telemetria em tempo real, enquanto o REST/HTTP é utilizado para integração estruturada com os sistemas corporativos FIS. A separação entre protocolos de transporte e de integração garante escalabilidade, baixo overhead e confiabilidade na comunicação entre OT e IT.

&emsp; A escolha dos protocolos de comunicação não foi arbitrária, mas baseada nas características técnicas de cada tecnologia, no tipo de dado transmitido e no nível da arquitetura em que são aplicados. A tabela a seguir consolida os critérios técnicos que orientaram essas decisões.

| Protocolo | Motivo técnico                          | Aplicação no projeto              | Limitações            |
| --------- | --------------------------------------- | --------------------------------- | --------------------- |
| MQTT      | Baixa latência, publish/subscribe, leve | Telemetria contínua PLC → Gateway | Não transacional      |
| REST/HTTP | Padronização corporativa e APIs         | Gateway → FIS / DB2               | Overhead maior        |
| TCP/IP    | Transporte confiável                    | Base de todas as comunicações     | Não define payload    |
| OPC-UA    | Interoperabilidade industrial           | Integração multi-fornecedor       | Complexidade          |
| DB Reader | Compatibilidade com legado              | Leitura de CLPs antigos           | Dependência de schema |

&emsp; Essa combinação de protocolos permite equilibrar desempenho, interoperabilidade e padronização corporativa, assegurando que cada camada da arquitetura utilize a tecnologia mais adequada ao seu papel funcional.


#### 1.1.3. Serviços de dados

&emsp; Os serviços de dados da Volkswagen são estruturados para garantir segurança e controle total sobre as informações geradas na produção. A seguir, descreve-se como a empresa realiza o armazenamento e o processamento desses dados.

&emsp; No contexto deste projeto, a Volkswagen não utiliza nuvem, mas sim servidores locais, da própria marca. Assim, eles optam por utilizar o Fis IOT, para processamento de dados e o DB2 que é o banco de dados local deles, para armazenar os dados, sendo que este fica dentro do sistema deles, chamado Fis EQS.

#### 1.1.4. Aplicações e dashboards de monitoramento

&emsp; Quanto a etapa de visualização de dados, esta ainda é uma lacuna no processo atual da Volkswagen, em razão da ausência de dashboards de monitoramento, ferramenta visual que organiza e exibe dados em tempo real. Por isso, no parágrafo seguinte será abordado como esses dados são utilizados atualmente e de que forma sua visualização pode ser aprimorada.

&emsp; Como a Volkswagen não possui dashboards de monitoramento, atualmente, no setor em que estamos atuando, as informações são transmitidas por MQTT até o Gateway FIS-IoT e, após padronização, armazenadas no banco de dados IBM DB2, mas o processo acaba aí, e a visualização é limitada ao acesso desse banco de dados. Pensando nisso, o objetivo do nosso projeto é justamente criar o dashboard, para facilitar a visualização desses dados, e aumentar a quantidade de insights criados no processo de montagem dos veículos, buscando inclusive, otimizar os estoques disponíveis.

### 1.2 Integração e Fluxo de Dados

#### 1.2.1. Fluxo de informações

```
Sensores e atuadores  
  ↓  
Controladores industriais (PLCs)  
  ↓  
Gateway FIS-IoT (padronização dos dados)  
  ↓  
Banco local IBM DB2 (armazenamento e processamento interno)  
  ↓  
FIS-eQS / FIS-KERN  
  ↓  
Dashboards e estações FIS
```

&emsp; O ciclo de dados começa nos sensores e atuadores instalados nas linhas de montagem, que coletam medições, identificações e estados do processo. Esses sinais são concentrados nos controladores lógicos programáveis (PLCs), responsáveis por consolidar as informações de campo e aplicar a lógica de controle.

&emsp; Em seguida, os PLCs se comunicam com o gateway FIS-IoT, que converte os dados para o formato padronizado Volkswagen e os envia para o banco local IBM DB2. Esse banco funciona como o repositório principal da planta, armazenando os registros de processo e servindo como fonte para os módulos corporativos do FIS-eQS e FIS-KERN.

&emsp; Após o processamento local no DB2, os resultados são disponibilizados nas estações FIS e dashboards da intranet, de onde podem ser consolidados posteriormente pelo ambiente global do FIS.

#### 1.2.2. Formato e frequências dos dados

&emsp; As informações são transmitidas em mensagens estruturadas geradas pelo FIS-IoT. Cada mensagem contém identificadores, valores medidos, códigos de lote e status de inspeção. A periodicidade depende do processo: medições contínuas são enviadas em tempo real, enquanto eventos de inspeção ou marcação são registrados sob demanda.

&emsp; O gateway FIS-IoT mantém um buffer local que armazena temporariamente os dados quando há falhas de comunicação, garantindo que nenhuma informação se perca antes de ser gravada no banco DB2.

#### 1.2.3. Autenticação e segurança da informação

&emsp; Toda a comunicação ocorre dentro da rede interna Volkswagen, segmentada e protegida por firewalls industriais. Os dispositivos integrados passam por validação técnica e controle de acesso, seguindo as políticas de segurança OT-IT corporativas.

&emsp; O acesso às informações é restrito às estações FIS, por meio da intranet corporativa e autenticação de usuários com perfis definidos. Não há transmissão de dados para nuvens, assegurando sigilo e rastreabilidade completa dos registros industriais.

&emsp; No modelo atual, o FIS-IoT integra os dados de sensores e controladores à base IBM DB2 local, que centraliza e distribui as informações aos módulos do sistema FIS. Essa arquitetura totalmente interna garante confiabilidade, segurança e continuidade operacional.

### 1.3 Justificativas Técnicas

&emsp; Na seção 1.3, o grupo busca apresentar as razões para as escolhas tecnológicas feitas, ou seja, o motivo pelo qual o uso de IoT é de extrema importância na linha de montagem da Volkswagen. 


#### 1.3.1. Monitoramento contínuo e prevenção de falhas
&emsp; O uso de IoT, permite que items como o próprio carro que está sendo montado, as rodas, os bancos e outras peças, sejam identificadas através de uma etiqueta com um código de barras, por meio de sensores. Essa identificação ocorre em vários pontos da linha de montagem, garantindo monitoramento contínuo e, consequentemente, uma prevenção de falhas maior, já que torna possível a identificação de anomalias antes que causem tempo de inatividade na produção e custos de manutenção. 

&emsp; Assim, o sistema da linha de montagem se torna mais eficiente em seu processo, uma vez que a comunicação entre sensores e controladores permite ajustes automáticos, reduz o retrabalho e assegura maior padronização na qualidade dos veículos produzidos.

#### 1.3.2. Tomada de decisão baseada em dados
&emsp; Com o uso do IoT, a Volkswagen consegue gerenciar melhor o processo da linha de montagem em tempo real, fazendo com que seja possível tomar decisões mais rápidas e embasadas, ao olhar para os dados que atualmente estão sendo guardados no DB2. Apesar disso, para que essa tomada de decisões seja ainda mais eficiente, a implementação de um dashboard de simples usabilidade, faz total diferença. 

#### 1.3.3. Sustentabilidade e controle de recursos 
&emsp; Ao otimizar o controle de estoque e reduzir a quantidade de retrabalhos, em razão do uso das informações fornecidas pelo IoT, a Volkswagen consegue reduzir desperdícios com consumo de energia e materiais, por exemplo, se alinhando ainda mais com as metas voltadas às práticas ESG (principalmente, no escopo ambiental) que possuem.


## 2. Precificação da Infraestrutura e do Produto

### 2.1 Visão Geral

&emsp;  A precificação da arquitetura IoT proposta considera os componentes físicos e digitais utilizados no chão de fábrica da Volkswagen. Esses itens incluem sensores industriais, câmeras de leitura e visão, PLCs, gateways FIS IoT, servidores locais e softwares corporativos. O objetivo é analisar como os custos variam em diferentes cenários de aquisição e implantação, avaliando também o impacto dessas variações no fluxo de caixa, na estratégia operacional e no cronograma de implementação. A análise considera três panoramas distintos: produção em larga escala, produção em baixa escala e importação de equipamentos para o mercado brasileiro (OCDE).

### 2.2 Cenário de Produção em Larga Escala

&emsp;  No cenário de produção em larga escala, a Volkswagen se beneficia diretamente de sua capacidade de compra corporativa, contratos globais e infraestrutura técnica já consolidada. A operação fabril de alta complexidade permite diluir custos fixos de infraestrutura e suporte em um grande volume de equipamentos e dispositivos conectados. O efeito escala reduz o custo unitário dos sensores, gateways e licenças internas, além de mitigar riscos graças à padronização de processos e equipamentos homologados.

&emsp; A capacidade de integração com o FIS IoT e com o banco DB2 local, ambos já estabelecidos, contribui significativamente para otimizar os investimentos em TI e OT. Nesse cenário, o fluxo de caixa tende a ser previsível, e os contratos de fornecimento trazem maior estabilidade de custos ao longo do tempo. Dessa maneira, a empresa mantém alto nível de confiabilidade operacional com investimentos que acompanham a expansão contínua da digitalização fabril.

#### Estimativa de valores para larga escala:

| Componente                     | Custo estimado base (R$) |
| ------------------------------ | ------------------------ |
| Sensor de torque               | 18.000                   |
| Sensor óptico/presença         | 2.500                    |
| Sensor de temperatura PT100    | 1.200                    |
| Atuador pneumático             | 2.000                    |
| Parafusadeira eletrônica       | 35.000                   |
| PLC Siemens S7-1500            | 22.000                   |
| Gateway FIS-IoT (Edge Node)    | 15.000                   |
| Servidor IBM Power (DB2 local) | 95.000                   |
| Switch industrial L3 (Huawei)  | 12.000                   |

No cenário de larga escala, poderemos aplicar um desconto de ~10% sobre esses valores (por volume e negociação), resultando em custos unitários estimados ~90% dos valores base.

&emsp; As estimativas de custo apresentadas nos cenários a seguir foram elaboradas com base em premissas operacionais e contratuais realistas, considerando o contexto industrial da Volkswagen do Brasil e práticas comuns de aquisição corporativa.

- Considerou-se uma planta com 2 linhas de montagem (rodas e bancos).
- Cada linha possui 25 estações monitoradas.
- Horizonte de análise: 24 meses.
- Descontos corporativos aplicáveis em larga escala estimados em ~10%, baseados em contratos globais e volume.
- Custos de integração e manutenção não foram incluídos no CAPEX, pois utilizam equipes internas.
- Valores estimados com base em cotações de mercado entre 2024–2025.

&emsp; Essas premissas garantem consistência entre os cenários analisados, permitindo comparar os impactos financeiros de cada estratégia de implantação de forma coerente e transparente.

### 2.3 Cenário de Produção em Baixa Escala

&emsp; Em um cenário de implantação reduzida ou piloto, os custos unitários aumentam devido à ausência de economias de escala. A aquisição de sensores e equipamentos em menor quantidade, combinada a um ciclo de validação incremental, exige um esforço técnico adicional para configuração e integração. Quando os investimentos acontecem em pequenas fases, o retorno financeiro costuma ser mais lento, pois os benefícios operacionais ainda não se distribuem amplamente pela cadeia produtiva.

&emsp; Além disso, os recursos de suporte e manutenção dedicados ao piloto tendem a representar um percentual maior do orçamento. Embora esse modelo seja mais custoso por unidade, ele reduz riscos de investimento ao permitir validar hipóteses tecnológicas e de desempenho antes de expandir a implantação para toda a planta industrial.

#### Estimativa de valores para baixa escala

| Componente                  | Estimativa baixa escala (R$) |
| --------------------------- | ---------------------------- |
| Sensor de torque            | 21.600                       |
| Sensor óptico/presença      | 3.000                        |
| Sensor de temperatura PT100 | 1.440                        |
| Atuador pneumático          | 2.400                        |
| Parafusadeira eletrônica    | 42.000                       |
| PLC Siemens S7-1500         | 26.400                       |
| Gateway FIS-IoT             | 18.000                       |
| Servidor IBM Power          | 114.000                      |
| Switch industrial L3        | 14.400                       |

### 2.4 Cenário de Importação de Equipamentos para o Mercado Brasileiro

&emsp; No contexto brasileiro, parte dos sensores industriais utilizados pela Volkswagen, especialmente leitores ópticos e equipamentos especializados, são importados. Esse fator traz desafios importantes para o planejamento financeiro. Tarifas aduaneiras, variação cambial e períodos de transporte podem aumentar o custo total e exigir maior capital de giro. Em alguns casos, é necessário manter estoque preventivo de peças para garantir a continuidade operacional da fábrica, o que impacta diretamente o fluxo de caixa.

&emsp; Ainda assim, a importação se justifica pela necessidade de atender aos padrões industriais globais da Volkswagen e manter a compatibilidade e confiabilidade dos sistemas já homologados pela matriz. Essa abordagem fortalece a robustez da operação, mas exige planejamento estratégico e previsibilidade financeira para mitigar riscos logísticos e cambiais.

#### Estimativa de valores de importação

| Componente                  | Estimativa importação (R$) |
| --------------------------- | -------------------------- |
| Sensor de torque            | 24.300                     |
| Sensor óptico/presença      | 3.375                      |
| Sensor de temperatura PT100 | 1.620                      |
| Atuador pneumático          | 2.700                      |
| Parafusadeira eletrônica    | 47.250                     |
| PLC Siemens S7-1500         | 29.700                     |
| Gateway FIS-IoT             | 20.250                     |
| Servidor IBM Power          | 128.250                    |
| Switch industrial L3        | 16.200                     |


### 2.5 Impactos no Fluxo de Caixa, Custos e Logística

&emsp; A análise dos cenários deixa evidente que o fluxo de caixa e o desembolso financeiro variam de acordo com a amplitude do projeto e sua estratégia de implantação. A produção em larga escala favorece previsibilidade financeira, contratos corporativos e melhor custo-benefício. O modelo de baixa escala, embora mais custoso por unidade, oferece flexibilidade para experimentação e redução de risco antes da expansão plena. 

&emsp; No caso de importações, a robustez operacional desejada vem acompanhada de exposição cambial e necessidade de planejamento logístico mais rigoroso. Em todas as situações, a presença de infraestrutura local robusta, equipe interna especializada e padrões corporativos globalmente definidos minimizam custos operacionais e garantem continuidade de processo. Assim, a estratégia mais eficiente combina validação incremental com expansão planejada, preservando a confiabilidade industrial necessária a uma montadora global, ao mesmo tempo em que otimiza investimentos ao longo do ciclo de vida do projeto

**Fluxo de caixa:**
- Larga escala: desembolso maior em valor absoluto, mas maior amortização e retorno mais rápido; OPEX por unidade reduzido.
- Baixa escala: desembolso menor, porém retorno diluído e mais lento; custo por unidade elevado.
- Importação: requer maior capital de giro, pode haver atraso de retorno, risco cambial e estoque imobilizado, o que pressiona o ciclo financeiro.

**Variação de custo:**
- Equipamentos importados +35% sobre base estimada.
- Implantação em baixa escala +20% sobre base.
- Implantação em larga escala ~-10% sobre base (volume e padronização)

**Desafios Logísticos:**
- Lead-times de importação, variação cambial, tarifas (Brasil) e necessidade de estoque preventivo para evitar paralisações.
- Integração de fornecedores locais vs globais: padronização técnica da Volkswagen exige homologação, o que pode elevar custo e tempo.
- Planejamento rígido necessário para antecipar manutenção e substituição – particularmente crítico em ambiente de produção intensa.

&emsp; No projeto de infraestrutura IoT da Volkswagen no Brasil, o modelo de precificação deve refletir a importância da escala operacional, da integração padronizada e do planejamento logístico/cambial. A estratégia ideal é validar em pequena escala e expandir gradualmente, garantindo eficiência e controle financeiro.

*&emsp; Os valores estimados para os componentes da infraestrutura foram definidos com base em uma ampla pesquisa de mercado junto a fornecedores homologados (sensores Atlas Copco/HBM, sensores ópticos KEYENCE/SICK, PLCs Siemens S7-1500, servidores IBM Power, etc.), além de referências técnicas de implantação de IoT/IIoT em ambientes industriais.*

*&emsp; As variações percentuais (+20% para baixa escala / +35% para importação) refletem ajustes por menor volume, complexidade de integração, logística internacional e câmbio, conforme demonstrado em estudos de adoção de IoT que mostram custos maiores para implantações em baixa escala ou com importação de equipamentos.<sup><a href="#ref10">10</a></sup>*

## 3. Arquitetura no Contexto Administrativo
 
&emsp; A arquitetura IoT proposta para a Volkswagen do Brasil, especialmente na linha de montagem de rodas e bancos, não é apenas um conjunto de dispositivos conectados<sup><a href="#ref9">9</a></sup>. Ela representa uma estrutura administrativa e contratual que define como diferentes fornecedores e equipes internas devem atuar para garantir que o sistema funcione de forma padronizada, segura e eficiente.

### 3.1 Conceito de Arquitetura como Contrato com Fornecedores

&emsp; No ambiente corporativo da Volkswagen, a arquitetura IoT é tratada como um acordo institucional, um conjunto de padrões técnicos e administrativos que regulam a interação entre sistemas, dispositivos e fornecedores.
Dessa maneira, para um componente ser integrado à linha de produção, ele deve atender às especificações estabelecidas pela Volkswagen e aos requisitos da área de Qualidade Assegurada. Esse processo formaliza a arquitetura como um contrato operacional, assegurando que todos os elementos da cadeia (sensores, controladores, gateways e softwares) sejam compatíveis e interoperáveis.

&emsp; O Diagrama IoT ilustra essa relação ao determinar que apenas equipamentos homologados (como leitores Keyence, sensores SICK e PLCs Siemens ou Phoenix) possam se conectar à infraestrutura interna, utilizando protocolos padronizados como TCP, MQTT, OPC e REST. Essa padronização técnica atua como um “contrato de compatibilidade”, garantindo a confiabilidade dos fluxos de dados e evitando falhas de integração entre diferentes fornecedores.

&emsp; Desse modo, a arquitetura IoT deixa de ser apenas um desenho técnico e passa a funcionar como um instrumento de governança que define, com clareza, os limites, deveres e interdependências entre todos os envolvidos no ecossistema produtivo.

### 3.2 Responsabilidades Definidas dos Fornecedores

&emsp; Cada parte envolvida na arquitetura tem funções e responsabilidades bem definidas. Os fornecedores de sensores, como SICK e Keyence, são responsáveis pela instalação, calibração e manutenção dos dispositivos de leitura. Além disso, os parceiros de automação, como Siemens e Phoenix Contact, asseguram a programação e operação correta dos PLCs, garantindo a confiabilidade da coleta e do envio de dados para o servidor.

&emsp; A equipe interna de TI da Volkswagen gerencia o ambiente Node-RED, responsável por processar e transformar os dados operacionais em informações gerenciais. As áreas de Qualidade, Logística e Operações supervisionam o uso dessas informações, validando se o comportamento do sistema está alinhado com as metas de produção e indicadores do FIS (Factory Information System).

&emsp; Essa divisão de responsabilidades estabelece uma linha clara de atuação: cada fornecedor responde pelo desempenho do seu componente dentro da arquitetura, enquanto a Volkswagen mantém o controle sobre o fluxo e a integridade dos dados. Com isso, o processo de rastreabilidade de falhas se torna mais preciso, permitindo identificar rapidamente se o problema é originado em um sensor, em uma camada lógica ou na comunicação entre sistemas.

&emsp; Para garantir viabilidade operacional e governança técnica, as responsabilidades dos fornecedores e equipes internas são formalizadas por meio de critérios de serviço, níveis de disponibilidade e tempo de resposta.

| Camada        | Responsável    | Componente       | SLA    | MTTR |
| ------------- | -------------- | ---------------- | ------ | ---- |
| Percepção     | Keyence / SICK | Sensores ópticos | 99,5%  | 4h   |
| Controle      | Siemens        | PLCs S7          | 99,9%  | 2h   |
| Comunicação   | VW TI          | Gateway FIS-IoT  | 99,9%  | 1h   |
| Processamento | VW TI          | DB2 / FIS        | 99,95% | 1h   |
| Aplicação     | VW TI          | Dashboards FIS   | 99,5%  | 2h   |

&emsp; Esse modelo de responsabilidades assegura rastreabilidade técnica, redução do tempo de indisponibilidade e clareza contratual, fortalecendo a arquitetura IoT como um instrumento de governança operacional.

### 3.3 Critérios de Viabilidade Operacional

&emsp; No aspecto técnico, o sistema opera em ambiente AIX 7.3 com PowerHA 7.2.7.1, suportando protocolos industriais consolidados (TCP, MQTT e OPC). Essa base permite integrar novos dispositivos sem a necessidade de reestruturar o ambiente, mantendo padronização e escalabilidade.

&emsp; Na dimensão econômica, o projeto prioriza o uso da infraestrutura existente, aproveitando sensores, leitores e servidores já presentes nas plantas. Essa estratégia reduz investimentos em CAPEX e possibilita implantação modular, iniciando pelas linhas críticas (rodas e bancos) e evoluindo gradualmente conforme a maturidade do sistema.

&emsp; No campo administrativo, a arquitetura está diretamente vinculada ao painel de observabilidade previsto no projeto, que centraliza dados operacionais em tempo real. Esse painel orienta a tomada de decisão do coordenador de logística e dos supervisores, permitindo prever gargalos, monitorar o consumo de peças e ajustar estoques de forma proativa.

&emsp; Dessa forma, a arquitetura IoT deixa de ser apenas um sistema técnico e passa a ser um ferramenta de gestão estratégica, um modelo operacional autossustentável, em que a tecnologia é integrada às decisões administrativas e os contratos com fornecedores se tornam extensões da própia arquitettura, ajudando a Volkswagen a aumentar a eficiência da montagem e reduzir o índice de peças rejeitadas.

&emsp; A arquitetura IoT, no contexto administrativo da Volkswagen do Brasil, consolida-se como um instrumento de governança técnica e contratual. Ela define padrões, responsabilidades e critérios que asseguram a integração segura e eficiente entre fornecedores, equipamentos e sistemas internos. Mais do que uma base tecnológica, trata-se de uma estrutura organizacional que conecta as decisões de negócio à operação fabril, sustentando a confiabilidade e a continuidade do processo produtivo.

## 4. Diagrama da Arquitetura

&emsp; A arquitetura IoT da Volkswagen é composta por quatro camadas interconectadas que viabilizam a percepção, comunicação, processamento e aplicação de dados industriais em tempo real. Essa estrutura permite a integração completa entre o chão de fábrica e os sistemas corporativos do grupo, operando integralmente dentro da infraestrutura local (on-premises), sem utilização de nuvem externa. O modelo apresentado representa o estado atual (AS-IS) da planta, com base no módulo corporativo FIS-IoT, que integra sensores, controladores, gateways e sistemas.<sup><a href="#ref8">8</a></sup>

### 4.1 Desenvolvimento do Diagrama
&emsp; O diagrama abaixo representa a estrutura completa da arquitetura FIS-IoT, com a relação entre as camadas de **Percepção**, **Comunicação**, **Processamento** e **Aplicação**. 

<div align="center">
  <small><strong style="font-size: 12px;">FIGURA 1 – Arquitetura IoT</strong></small><br>
  <img src="/assets/sprint2/ArquiteturaIoT.png" alt="Arquitetura IoT" width="700"/><br>
  <small style="margin-top: 4px; font-size: 10px;">Source: Desenvolvido pelo grupo</small><br>
</div>
 
&emsp; O diagrama da arquitetura IoT foi desenvolvido utilizando a ferramenta Draw.io e está disponível no repositório do projeto em formato editável (.drawio), permitindo versionamento, auditoria técnica e futuras evoluções da arquitetura.

Arquivo fonte (editável):
`docs/ArquiteturaIoT.drawio`

Versão de visualização:
`assets/sprint2/ArquiteturaIoT.png`


### 4.2 Descrição dos Fluxos

#### **Camada de percepção**
&emsp; A camada de Percepção é o nível mais próximo do processo físico e tem a função de capturar dados brutos e executar ações de controle local. Nela estão os sensores, câmeras, antenas RFID e atuadores instalados nas linhas de montagem (rodas e bancos).

**Sensores utilizados**
- Sensores de torque (Atlas Copco / HBM): medem força de aperto em fixações críticas.
- Sensores de presença e posição (KEYENCE): detectam peças instaladas e posicionamento durante a montagem.
- Sensores ópticos (KEYENCE / SICK): realizam medições dimensionais e leitura de DataMatrix.
- Sensores de verificação de material: confirmam o tipo e integridade de cada componente.
- Antenas RFID (SICK RFU630b): identificam veículos e subconjuntos através de tags UHF.
- Câmeras industriais (KEYENCE / Cognex): realizam leitura visual e validação de montagem.

**Atuadores utilizados**
- Parafusadeiras eletrônicas Atlas Copco Tensor STB: aplicam torque controlado e reportam valores via Ethernet/IP.
- Atuadores pneumáticos Festo DSBC: movimentam e fixam peças em estações automáticas.
- Relés Siemens Sirius 3RT: realizam acionamento elétrico e controle de testes automatizados.

&emsp; Essa camada converte fenômenos físicos (pressão, torque, posição, códigos, presença) em sinais digitais e executa ações conforme a lógica definida nos controladores industriais. Esses dados são enviados para a camada de Comunicação via interfaces digitais e protocolos industriais.

#### **Camada de comunicação**

&emsp; A camada de Comunicação estabelece a ponte entre o chão de fábrica (OT) e o ambiente lógico do FIS-IoT. Ela é composta pelos controladores industriais (PLCs), pelo Gateway FIS-IoT Local, e pela infraestrutura de redes físicas e protocolos de comunicação.

**Controladores Industriais (PLCs)**
&emsp; Os PLCs atuam como dispositivos Edge, ou seja, executam o controle local do processo e publicam dados em tempo real para os sistemas superiores. Eles coletam, processam e publicam medições de sensores e status de atuadores.

- Siemens S7-1200 / S7-1500 – comunicação via TCP/IP, OPC-UA, e MQTT.
- Phoenix Contact ILC 131 ETH – suporte a OPC-UA / Modbus TCP.
- Rockwell ControlLogix / MicroLogix – integração via Ethernet/IP e DB Reader.

&emsp; Com isso, os controladores executam controle de sequência e lógica de operação em tempo real, publicam dados contínuos via MQTT sobre TCP/IP para o gateway, gerenciam falhas de rede com buffer interno e reconexão automática e atuam como ponto de interface entre sensores e sistemas corporativos.

**Gateway FIS-IoT**

&emsp; O Gateway FIS-IoT Local é o principal elemento de integração da camada de Comunicação. Ele conecta a rede industrial ao ambiente de processamento corporativo, garantindo interoperabilidade entre dispositivos de diferentes fabricantes. Sua função é traduzir, padronizar e encaminhar dados de campo no formato corporativo da Volkswagen.

1. **Tradução de Protocolos:** converte mensagens **MQTT → REST/HTTP**, adequando-as ao **padrão corporativo FIS**.
2. **Agregação de Dados:** consolida informações provenientes de múltiplos **PLCs e sensores**, unificando fluxos de telemetria.
3. **Padronização de Formatos:** aplica o **FIS Data Schema (JSON/SQL)**, garantindo consistência e compatibilidade entre sistemas.
4. **Processamento Edge:** executa **pré-validação**, **filtragem de ruídos**, **enriquecimento de dados** (timestamp, ID de estação) e **cálculo de métricas locais** antes do envio à nuvem.
5. **Armazenamento Temporário (Buffer Local):** mantém dados em **cache** para assegurar **tolerância a falhas de rede** e evitar perda de informações.
6. **Encaminhamento Estruturado:** envia dados processados via **REST API** para o **Banco IBM DB2 Local**, dentro da infraestrutura corporativa.
7. **Monitoramento e Diagnóstico:** registra **logs de rede**, **status de comunicação** e **métricas de desempenho**, permitindo rastreabilidade e auditoria operacional.

&emsp; O gateway executa sobre Node-RED Runtime em ambiente Linux embarcado / Servidor FIS-IoT Local, hospedado na rede interna da planta. Desse modo, garante a interoperabilidade OT/IT, realizando tradução de protocolos, padronização e armazenamento temporário para comunicação contínua e confiável.

Protocolos de Comunicação

| **Protocolo** | **Função técnica** | **Aplicação na arquitetura** |
|----------------|--------------------|-------------------------------|
| **TCP/IP** | Protocolo base de transporte confiável de dados. | Comunicação entre **PLCs**, **Gateway** e **Servidor**. |
| **MQTT** | Protocolo leve de mensageria (**publish/subscribe**) ideal para telemetria contínua e dados de sensores em tempo real. | **PLC → Gateway FIS-IoT** |
| **REST/HTTP** | API corporativa padronizada, baseada em requisições HTTP. Utilizada para envio de dados formatados e integração com sistemas **FIS**. | **Gateway → FIS-IoT / DB2 / FIS-eQS** |
| **OPC-UA** | Protocolo industrial para interoperabilidade entre dispositivos de fabricantes distintos, com estrutura de dados hierárquica. | **Siemens / Phoenix / Rockwell** |
| **DB Reader** | Método de leitura direta de bancos locais em controladores. Usado em controladores legados sem suporte **MQTT**. | **Rockwell / Siemens legado** |

&emsp; Cada protocolo desempenha uma função específica: TCP/IP transporta, MQTT transmite dados em tempo real, REST integra via API, e OPC-UA garante padronização e interoperabilidade.

**Redes físicas**

&emsp; As redes físicas são a camada de infraestrutura responsável por transportar os dados de campo. Elas diferem dos protocolos de comunicação e determinam o meio físico e a taxa de transmissão. Com isso, devem fornecer conectividade estável e redundante, suportando transmissão de dados em tempo real e isolando as redes industriais (OT) das redes corporativas (IT) com segurança.

| **Rede Física** | **Padrão / Tecnologia** | **Aplicação** |
|------------------|--------------------------|----------------|
| **Ethernet Industrial** | Profinet / Modbus TCP / Cat6A F/UTP | Conexão entre **PLCs**, **Gateway** e **Servidor** |
| **Wi-Fi** | IEEE 802.11 (2.4 / 5 GHz) | **Dispositivos móveis** e **estações de inspeção internas** |
| **Zigbee** | IEEE 802.15.4 | **Sensores sem fio** e **módulos de apoio** |
| **Switches Huawei L3** | VLAN Industrial segmentada | **Rede OT ↔ IT** com **QoS priorizado** |

#### **Camada de processamento**

&emsp; A Camada de Processamento é o núcleo lógico do sistema IoT. Nela, os dados coletados e padronizados pela camada de Comunicação são processados, validados e armazenados. Esta camada possui dois níveis distintos: Edge (Campo) e Servidor Local.

**Edge**
- Localizado nos PLCs e no Gateway FIS-IoT.
- Executa controle direto, pré-validação e publicação contínua via MQTT.
- Garante operação autônoma em caso de perda de comunicação com o servidor.
- Agrega e valida dados de sensores, incluindo timestamp, status e qualidade do sinal.

**Servidor**
- Servidor IBM Power (AIX 7.3 + PowerHA 7.2.7.1): ambiente redundante e de alta disponibilidade, executando o middleware FIS-IoT.
- Serviço FIS-IoT: converte mensagens MQTT em registros SQL, aplica regras de rastreabilidade e fornece APIs REST para o FIS-KERN e FIS-eQS.
- Banco de Dados IBM DB2 Local: repositório central da planta, armazenando dados de produção, medições e eventos.
- Node-RED Runtime: organiza telegramas e realiza integração entre protocolos e aplicações.
- APIs Internas (REST): permitem consultas, relatórios e sincronização com o FIS global.

&emsp; O processamento edge garante reatividade local e tolerância a falhas, enquanto o servidor consolida e distribui os dados corporativos. Juntos, formam uma arquitetura híbrida de processamento distribuído, segura e auditável.

#### **Camada de aplicação**

&emsp; A Camada de Aplicação transforma os dados processados em informações operacionais e indicadores de desempenho (KPIs).
Ela representa a interface de supervisão e análise da arquitetura.

**Servidor**
- FIS-KERN: módulo central de integração; coordena o fluxo de produção e registra logs.
- FIS-eQS: módulo de qualidade; processa inspeções e defeitos, gera indicadores de desempenho e relatórios.
- Servidor Web FIS: hospeda dashboards, APIs REST e relatórios.
- DB2 Local: fornece dados processados em tempo real às aplicações corporativas.

**Cliente** 

- Estações FIS: terminais industriais na linha de montagem.
- Dashboards corporativos: painéis web em tempo real (eficiência, retrabalho, OEE, falhas).
- Portais Intranet VW: acesso via HTTP/HTTPS com autenticação Active Directory e controle de perfis.

&emsp; Dessa forma, o sistema é capaz de consolidar, interpretar e exibir informações de produção e qualidade, garantindo transparência do processo e suporte à decisão operacional e estratégica.

## 5. Funcionalidades dos Componentes

### 5.1 Sensores
&emsp; Os sensores instalados nas linhas de montagem são responsáveis pela coleta contínua de variáveis críticas de processo e qualidade. Entre os principais dispositivos estão sensores de torque (Atlas Copco / HBM), sensores de presença e posição (KEYENCE), sensores ópticos (KEYENCE / SICK), sensores de temperatura PT100, transdutores de pressão e módulos piezoelétricos de vibração.

&emsp; Cada tipo de sensor é configurado para operar em frequência de leitura compatível com a dinâmica do processo: medições de torque e vibração são realizadas em ciclos de 100 ms, enquanto leituras de temperatura, pressão e posição ocorrem a cada 1 s.
A comunicação é feita por interfaces IO-Link, Modbus TCP ou Profinet, conectadas diretamente aos PLCs Siemens S7-1500, que agregam e publicam os dados via MQTT para o gateway FIS-IoT.

&emsp; Todos os sensores seguem padrões de calibração e rastreabilidade definidos pelo FIS-QM, garantindo que os valores medidos possam ser associados ao lote de produção e ao componente físico correspondente.

### 5.2 Atuadores
&emsp; Os atuadores são os elementos de execução responsáveis por transformar comandos lógicos em ações físicas sobre o processo. O conjunto inclui atuadores pneumáticos Festo DSBC, motores elétricos Siemens, relés Sirius 3RT e parafusadeiras eletrônicas Atlas Copco Tensor STB, todos integrados aos controladores via Profinet e Ethernet/IP.

&emsp; As ações realizadas abrangem movimentação de peças, fixação, aperto controlado e sinalização de status. O controle é feito localmente pelos PLCs, que aplicam lógica determinística em ciclo de scan e executam o comando conforme o estado do processo.
A supervisão e registro dos resultados (por exemplo, torque aplicado ou tempo de acionamento) são enviados ao Gateway FIS-IoT, que os padroniza e encaminha ao DB2 local para integração com o FIS-eQS.

&emsp; Esse modelo garante que as ações de campo permaneçam operacionais mesmo em caso de perda de conectividade, preservando autonomia e sincronização posterior dos dados via buffer do gateway.

### 5.3 Conectividade
&emsp; A conectividade forma a base física e lógica que interliga sensores, controladores, gateways e servidores. As tecnologias empregadas são selecionadas conforme criticidade do processo, alcance necessário e custo de infraestrutura.

- Ethernet Industrial (Cat6A / Profinet / Modbus TCP): meio principal de comunicação entre PLCs, Gateway FIS-IoT e Servidor IBM DB2, com taxa de 1 Gbps e baixa latência.
- Wi-Fi IEEE 802.11 a/b/g/n: aplicado em estações móveis de inspeção e coletores portáteis, com cobertura média de 100 m em ambiente fabril.
- Zigbee (IEEE 802.15.4): utilizado em sensores auxiliares de baixa potência e dispositivos sem fio de apoio, com topologia em malha e alcance de até 50 m.

&emsp; Essa infraestrutura garante comunicação determinística e segura entre os níveis de campo e aplicação, assegurando a integridade do fluxo de dados dentro da rede corporativa Volkswagen.

## 6. Visão geral

&emsp; A arquitetura FIS-IoT foi estruturada para unir desempenho técnico, padronização corporativa e custo viável. A seguir são apresentadas as especificações dos principais componentes utilizados, seus parâmetros de operação, custos estimados e os critérios que sustentam as decisões de projeto.

| **Componente**                 | **Modelo / Fabricante**                   | **Função**                          | **Faixa de Operação**       | **Consumo Médio** | **Custo Estimado (R$)** |
|--------------------------------|------------------------------------------|-------------------------------------|-----------------------------|-------------------|--------------------------|
| Sensor de torque               | Atlas Copco STwrench / HBM T12           | Mede torque e força de aperto       | 0–1000 Nm                   | 10 W              | 18.000                   |
| Sensor óptico / presença       | KEYENCE FS-N41 / SICK WTB4-3             | Detecta posição e montagem          | 24 VDC / 0–60 °C            | 3 W               | 2.500                    |
| Sensor de temperatura PT100    | WIKA TR10 / IFM TCC                      | Mede temperatura de processo        | −50 °C a +250 °C            | 2 W               | 1.200                    |
| Atuador pneumático             | Festo DSBC-32-100-PPV                    | Movimenta e fixa peças              | 6 bar / 0–50 °C             | —                 | 2.000                    |
| Parafusadeira eletrônica       | Atlas Copco Tensor STB                   | Aperto controlado e rastreável      | 18 VDC / 0–45 °C            | 80 W              | 35.000                   |
| Controlador lógico (PLC)       | Siemens S7-1500                          | Controle e coleta de dados          | 24 VDC / 0–60 °C            | 40 W              | 22.000                   |
| Gateway FIS-IoT local          | FIS-IoT Edge Node (Linux + Node-RED)     | Traduz e padroniza dados            | 24 VDC / 0–50 °C            | 25 W              | 15.000                   |
| Servidor IBM Power (DB2 local) | IBM Power9 + AIX 7.3                     | Armazenamento e processamento       | 230 VAC / 10–35 °C          | 500 W             | 95.000                   |
| Switch industrial L3           | Huawei S5720-28X-LI                      | Segmentação de rede e VLAN industrial | 220 VAC / 0–50 °C          | 60 W              | 12.000                   |


&emsp; As escolhas técnicas seguiram critérios de confiabilidade, custo-benefício e padronização corporativa.

- Custo-benefício: foram priorizados equipamentos já homologados pela Volkswagen, com bom histórico de durabilidade e manutenção simples. Isso reduz custos de integração e facilita reposição de peças.
- Confiabilidade: o uso de Profinet como rede principal garante estabilidade e baixo tempo de resposta entre PLCs, gateway e servidor. O Gateway FIS-IoT atua com buffer local para evitar perda de dados em falhas de rede.
- Escalabilidade: a arquitetura é modular e compatível com protocolos abertos (MQTT, REST, OPC-UA), permitindo a expansão para novas estações sem mudanças estruturais.

&emsp; As decisões de hardware e comunicação foram baseadas em componentes industriais consolidados, capazes de operar em regime contínuo e integrar-se diretamente ao ambiente FIS corporativo.

## 7. Desafios do Contexto Brasileiro

### 7.1 Logística e Importação

&emsp; Esta seção aborda os principais desafios enfrentados pelo Brasil no contexto logístico e de importação, analisando fatores como barreiras alfandegárias, altos custos de transporte e a dificuldade de acesso a peças e insumos no mercado nacional. Esses aspectos impactam diretamente a competitividade e a eficiência das operações da Volkswagen no país.

### 7.1.1 Barreiras alfandegárias 
&emsp; De acordo com o site do Governo Federal, "barreiras alfandegárias se referem a qualquer lei, regulamento, política ou prática estabelecidos por um país para controlar, dificultar ou impedir a entrada de produtos de outros países em seu território". Diante disso, e pensando no escopo do projeto em desenvolvimento para a Volkswagen, o grupo realizou uma pesquisa relacionada as barreiras quanto ao IoT, e assim, alguns fatores importantes foram descobertos. 

&emsp; O primeiro, é que entre os anos de 2021 e 2022, o Brasil passava por um momento de desestímulo no seu desenvolvimento tecnológico, em razão das barreiras alfandegárias, que eram entraves na importação de equipamentos e acabavam por inviabilizar alguns projetos. Isso segundo Paulo Spaccaquerche, presidente da Associação Brasileira de Internet das Coisas (Abinc).<sup><a href="#ref5">5</a></sup>

&emsp; Assim, a busca pela mudança desse paradigma começou a se tornar real, levando ao momento em que estamos vivendo hoje. Com a implementação da Lei nº 14.108/2020, que trazia a promessa de isentar dispositivos de IoT de taxas setoriais, a integração destes passou a ser viável no contexto brasileiro. Dessa forma, a Volkswagen hoje está em um momento oportuno para ampliar e amadurecer o uso de tecnologias IoT, consolidando uma cultura de dados mais estratégica na operação. 

&emsp; Quanto ao futuro, este está dependente da decisão que será tomada em relação ao Projeto de Lei nº 4635/2024 que ainda está em tramitação. Se for aprovado, resultaria no mantimento desses incentivos até 2030, facilitando o seu acesso pelos próximos 5 anos.<sup><a href="#ref3">3</a></sup>

### 7.1.2 Custos de transporte 

&emsp; Ao buscar entender os custos de transporte dos dispositivos IoT, temos que entender também o processo que eles passam para chegar até a fábrica da Volkswagen. Pensando nisso, a primeira coisa que o grupo descobriu, foi que a principal origem das importações de Tecnologias da Informação e Comunicação é a China, com 47,2% do valor total das importações de Tecnologias da Informação e Comunicação, seguida pelos Estados Unidos (10,9%) e pela Coreia (9,4%). Isso já faz com que seja possível estimar que grande parte dos transportes é feita por via marítima, por ser mais barato para trazer produtos provenientes de outros países. (ORGANISATION FOR ECONOMIC CO-OPERATION AND DEVELOPMENT)

&emsp; Diante disso, é imprescindível considerar três fatores principais: o frete internacional, o seguro de transporte/de carga, e os custos de logística interna (que seria o transporte da mercadoria do porto até o local de destino, geralmente feito através da malha rodoviária). É claro que esses valores variam muito, dependendo de alguns fatores, como quantidade de carga, local de onde estão vindo, e regulamentações específicas de cada país, mas já é possível começar a ter uma noção um pouco maior desses gastos.<sup><a href="#ref1">1</a></sup> 


### 7.1.3 Disponibilidade de peças no mercado nacional
&emsp; No Brasil, há mais de 43 milhões de acessos de dispositivos IoT, segundo a Anatel<sup><a href="#ref2">2</a></sup>. Porém, por mais que exista uma quantidade bem grande desses equipamentos no mercado nacional, o custo para fabricá-los aqui é alto, considerando que peças tecnológicas são, em sua maioria, importadas. Por isso, mesmo que seja possível produzir peças de sistema IoT no cenário brasileiro, muitas vezes não se mostram melhores quando analisando o aspecto financeiro, mesmo que para comprar de outros lugares, tenhamos que considerar taxas de importação e todo o seu processo também.<sup><a href="#ref16">16</a></sup>



### 7.2 Regulações e Certificações
&emsp; No Brasil, dispositivos eletrônicos e de automação precisam seguir normas da ANATEL e do INMETRO. A ANATEL regula produtos que usam radiofrequência, como módulos de comunicação e dispositivos IoT, exigindo homologação antes da comercialização. Já o INMETRO certifica equipamentos elétricos e eletrônicos, avaliando segurança, desempenho e conformidade com normas técnicas, como as ABNT NBR IEC 60079. Esses processos envolvem testes, documentação e selos de conformidade obrigatórios.<sup><a href="#ref2">2</a></sup>

&emsp; Fabricantes como Siemens, Phoenix Contact e Rockwell Automation já possuem dispositivos homologados no Brasil, demonstrando adequação às exigências nacionais. Essa conformidade assegura que os equipamentos atendam aos padrões de segurança e qualidade, permitindo sua utilização em projetos industriais e de IoT de forma regular e confiável.<sup><a href="#ref6">6</a></sup>

### 7.3 Estratégias de Mitigação

&emsp; Uma estratégia de mitigação para reduzir riscos logísticos e operacionais é contratar empresas como Omnilink, Sascar ou Autotrac, que oferecem serviços de rastreamento de cargas. <sup><a href="#ref13">13</a></sup><sup><a href="#ref15">15</a></sup>Assim, caso ocorra um roubo, a localização dos dispositivos pode ser identificada em tempo real. Essa medida é especialmente relevante considerando que eletrônicos são cargas de alto valor, frequentemente visadas em ocorrências desse tipo. Além disso, os seguros nem sempre cobrem o valor total da carga, e, mesmo quando o fazem, a indenização costuma se aplicar apenas em situações específicas, como o desaparecimento completo da mercadoria. (ENEBRA SEGUROS)

## 8. Benefícios Operacionais

&emsp; A implantação da arquitetura IoT na Volkswagen traz ganhos diretos para a operação, unindo tecnologia e eficiência no dia a dia da fábrica. Com os sensores e sistemas integrados, muitos processos que antes dependiam de verificações manuais passam a ocorrer de forma automática, reduzindo erros e aumentando a velocidade de produção.

&emsp; Além disso, a coleta contínua de dados garante melhor controle de qualidade, já que cada etapa do processo pode ser acompanhada em tempo real. Quando surge uma falha, ela é identificada rapidamente, evitando retrabalho e desperdício de peças.

&emsp; Outro ponto importante é a rastreabilidade: todas as informações ficam registradas, qual peça foi usada, quando e em qual veículo, facilitando auditorias e aumentando a segurança do processo.

&emsp; Os dashboards que serão desenvolvidos pelo grupo, também irão ajudam na tomada de decisão, permitindo que gestores e operadores visualizem indicadores e ajam antes que um problema cause impacto na produção.

&emsp; Por fim, o sistema oferece mais confiabilidade e integração, pois todos os equipamentos seguem padrões definidos pela Volkswagen, o que simplifica a comunicação entre diferentes áreas e fornecedores. Assim, a empresa consegue unir produtividade, qualidade e segurança, tornando o processo fabril mais inteligente e eficiente.

## 9. Referências

<br><a name="ref1">[1]:</a> ABCP CERTIFICAÇÃO. Sobre importação: principais custos na importação de produtos eletrônicos. Disponível em: https://abcpcertificacao.com.br/sobre-importacao-principais-custos-na-importacao-de-produtos-eletronicos/
. Acesso em: 7 nov. 2025.

<br><a name="ref2">[2]:</a> AGÊNCIA NACIONAL DE TELECOMUNICAÇÕES (ANATEL). Certificação de produtos — consulta de produtos certificados e homologados. Disponível em: https://www.gov.br/anatel/pt-br/regulado/certificacao-de-produtos
. Acesso em: 7 nov. 2025.

<br><a name="ref3">[3]:</a> BRASSCOM. IoT sem barreiras: por que a isenção tributária é essencial para o futuro digital do Brasil. Disponível em: https://brasscom.org.br/iot-sem-barreiras-por-que-a-isencao-tributaria-e-essencial-para-o-futuro-digital-do-brasil/
. Acesso em: 7 nov. 2025.

<br><a name="ref4">[4]:</a> GENEBRA SEGUROS. Seguro de carga: aliado contra o aumento de roubos e furtos. Disponível em: https://www.genebraseguros.com.br/seguro-de-carga-aliado-contra-o-aumento-de-roubos-e-furtos/
. Acesso em: 7 nov. 2025.

<br><a name="ref5">[5]:</a> INOVATIVOS. IoT avança no país: áreas de saúde, cidades inteligentes e agronegócio. Publicado em 13 abr. 2023. Disponível em: https://inovativos.com.br/2023/04/13/iot-avanca-pais-areas-saude-cidades-inteligentes-agronegocio/
. Acesso em: 7 nov. 2025.

<br><a name="ref6">[6]:</a> INSTITUTO NACIONAL DE METROLOGIA, QUALIDADE E TECNOLOGIA (INMETRO). Produtos certificados — lista de empresas. Disponível em: https://www.inmetro.gov.br/prodcert/empresas/lista.asp
. Acesso em: 7 nov. 2025.

<br><a name="ref7">[7]:</a> INTERNATIONAL TELECOMMUNICATION UNION. Recommendation ITU-T Y.2060: Overview of the Internet of Things. Genebra: ITU, 2012. Disponível em: https://www.itu.int/rec/T-REC-Y.2060-201206-I
. Acesso em: 6 nov. 2025.

<br><a name="ref8">[8]:</a> KAVRE, Mahesh S.; GADEKAR, Aditya; GADHADE, Yash. Four-layered IoT architecture. In: Internet of Things (IoT): A Survey. 2019. Disponível em: https://www.researchgate.net/publication/341848194_Internet_of_Things_IoT_A_Survey
. Acesso em: 6 nov. 2025.

<br><a name="ref9">[9]:</a> KROMMUANG, Apiwat; SUWUNNAMEK, Opal. Internet of Things (IoT) Application for Management in Automotive Parts Manufacturing. International Journal of Advanced Computer Science and Applications (IJACSA), v. 13, n. 4, p. 639–…, 2022. DOI: 10.14569/IJACSA.2022.0130474. Disponível em: https://www.researchgate.net/publication/360379630_Internet_of_Things_IoT_Application_for_Management_in_Automotive_Parts_Manufacturing
. Acesso em: 7 nov. 2025.

<br><a name="ref10">[10]:</a> KUKLA, Mateusz; KUKLA, Krzysztof; ŁOBOS, Krzysztof. Low-Cost Digitalization Solution through Scalable IIoT. Applied Sciences, v. 12, n. 17, p. 8571, 2022. DOI: 10.3390/app12178571. Disponível em: https://www.mdpi.com/2076-3417/12/17/8571
. Acesso em: 6 nov. 2025.

<br><a name="ref11">[11]:</a> MICROSOFT. Architecture and Best Practices for IoT Solutions. Azure IoT Blog, 2023. Disponível em: https://techcommunity.microsoft.com/t5/internet-of-things-blog/
. Acesso em: 6 nov. 2025.

<br><a name="ref12">[12]:</a> OECD. Measuring the Internet of Things: Case study on Internet of Things in manufacturing. Paris: OECD Publishing, 2023. Disponível em: https://www.oecd.org/en/publications/measuring-the-internet-of-things_021333b7-en/full-report/component-8.html
. Acesso em: 6 nov. 2025.

<br><a name="ref13">[13]:</a> OMNILINK. Omnicarga — solução de rastreamento e recuperação de cargas. Disponível em: https://www.omnilink.com.br/omnicarga/
. Acesso em: 7 nov. 2025.

<br><a name="ref14">[14]:</a> ORGANISATION FOR ECONOMIC CO-OPERATION AND DEVELOPMENT (OECD). Digital Trade Review of Brazil. Paris: OECD Publishing, 2022. Disponível em: https://www.oecd.org/content/dam/oecd/en/publications/reports/2022/09/digital-trade-review-of-brazil_71463ecc/0b046dfe-en.pdf
. Acesso em: 7 nov. 2025.

<br><a name="ref15">[15]:</a> SASCAR. Segurança da carga e do veículo. Disponível em: https://sascar.com.br/seguranca-da-carga-e-do-veiculo/
. Acesso em: 7 nov. 2025.

<br><a name="ref16">[16]:</a> TELETIME. Desafios no mercado de IoT e as soluções, segundo a Emnify. Publicado em 29 fev. 2024. Disponível em: https://teletime.com.br/29/02/2024/desafios-no-mercado-de-iot-e-as-solucoes-segundo-a-emnify/
. Acesso em: 7 nov. 2025.