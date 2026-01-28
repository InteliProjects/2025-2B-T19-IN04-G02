# S4 – Bill of Materials (BOM) 

## Informações Gerais

- Este arquivo está dentro da pasta "Docs de Negócios" do GitHub do Grupo, dedicada a esta Sprint: "Sprint 4"
- Mantém a consistência terminológica com o TAPI
- Figuras como .png e tabelas no próprio .md
- Fontes citadas ao longo do texto e na seção de "Referências" ao final do arquivo, utilizando normas ABNT

---

## 1. Lista de Componentes

Esta seção apresenta uma análise detalhada dos componentes necessários para a implementação do sistema IoT na linha de montagem da Volkswagen, especificamente voltados para as operações de montagem de rodas e bancos. O objetivo é fornecer uma visão completa dos equipamentos, seus custos unitários, quantidades necessárias, fornecedores potenciais e prazos de entrega, fundamentando assim a estimativa de investimento total do projeto.

O grupo fez uma tabela apresentando os componentes utilizados na Volkswagen atualmente, voltados a implmentação das rodas e dos bancos, na linha de montagem, com o intuito de estimar o custo unitário de cada componente, analisar as quantidades que são utilizadas atualmente, os possíveis fornecedores e o lead time, isto é, o período desde o pedido até a entrega final ao cliente. 


| Componente                  | Estimativa do custo unitário (R$) | Quantidade         | Fornecedor               | Lead Time | Observações |
| --------------------------- | -------------------------- |-------------------------- |--------------------------|--------------------------| --------------------------|
| Sensor de torque            | 18.000                     | 4                         | Atlas Copco STwrench / HBM T12 | 8–12 semanas | Estações críticas de aperto de rodas/bancos |
| Sensor óptico/presença      | 2.500                      | 12                        | KEYENCE FS-N41 / SICK WTB4-3 | 6–8 semanas | Detecção de posição/presença em múltiplas estações |
| Sensor de temperatura PT100 | 1.200                      | 6                         | WIKA TR10 / IFM TCC      | 4–6 semanas | Monitoramento de temperatura em pontos críticos |
| Atuador pneumático          | 2.000                      | 8                         | Festo DSBC-32-100-PPV    | 4–6 semanas | Movimentação/fixação de peças em estações automáticas |
| Parafusadeira eletrônica    | 35.000                     | 3                         | Atlas Copco Tensor STB   | 10–14 semanas | Equipamento crítico, item importado |
| PLC Siemens S7-1500         | 22.000                     | 3                         | Siemens                  | 8–10 semanas | Controle de células de montagem e integração com FIS-IoT |
| Gateway FIS-IoT             | 15.000                     | 2                         | FIS-IoT Edge Node (Linux + Node-RED) | 8–10 semanas | Tradução MQTT/REST e padronização de dados |
| Servidor IBM Power          | 95.000                     | 1                         | IBM Power9 + AIX 7.3     | 12–16 semanas | Servidor local de alto desempenho para DB2/FIS |
| Switch industrial L3        | 12.000                     | 2                         | Huawei S5720-28X-LI      | 4–6 semanas | Segmentação de rede OT/IT, VLAN industrial |
| DB2                         | 70.000,00 (valor da licença anual) |           1             |       IBM                 |2-3 semanas       |  O grupo irá considerar apenas 5% desse valor, pois é uma estimativa da parcela que é utilizada unicamente para a parte de bancos e rodas na linha de montagem, resultando em R$3.500,00  |
| Cabos industriais, patch panels etc. | 44.520 (lote) | 1 lote | Fornecedores locais (Multimarca) | 2–4 semanas | 10% do valor de hardware principal (cabos, dutos, racks, fixação) |

A lista de componentes apresentada demonstra a complexidade e o investimento necessário para a implementação do sistema IoT na linha de montagem. Os valores foram obtidos através de pesquisa de mercado junto a fornecedores homologados e representam uma estimativa realista baseada em catálogos técnicos e cotações de mercado. É importante destacar que os lead times variam significativamente entre os componentes, sendo necessário um planejamento cuidadoso para garantir a disponibilidade dos equipamentos no momento adequado da implantação.

### Serviços de Implementação

Além dos componentes físicos, a implementação do sistema IoT requer serviços especializados de instalação, configuração e integração. Esta subseção detalha os serviços necessários para transformar os componentes adquiridos em um sistema funcional e integrado, incluindo montagem mecânica, configuração de software e integração com sistemas existentes.

| Serviço                                       | Estimativa do custo (R$) | Quantidade | Fornecedor / Responsável      | Lead Time | Observações |
|-----------------------------------------------|--------------------------|------------|-------------------------------|-----------|-------------|
| Instalação de sensores e atuadores           | 25.000                   | 1          | Equipe de manutenção / integrador local | 4–6 semanas (paralelo à entrega dos equipamentos) | Montagem mecânica, fixação, passagem de cabos |
| Montagem de racks, painéis e infraestrutura  | 15.000                   | 1          | Integrador de automação       | 3–4 semanas | Painéis elétricos, organização de cabeamento |
| Configuração de PLCs e rede industrial       | 18.000                   | 1          | Equipe de automação/fornecedor PLC | 3–5 semanas | Lógica básica, endereçamento IP, VLANs, testes de comunicação |
| Configuração de Gateway FIS-IoT e servidor   | 15.458                   | 1          | TI/OT interna + parceiro FIS  | 3–5 semanas | Configuração inicial de fluxos MQTT/REST, integrações e testes |

> Os quatro serviços acima somam **R$ 73.458,00**, equivalentes a aproximadamente **15%** do valor total de hardware (equipamentos + infraestrutura).

Os serviços de implementação representam um investimento significativo, correspondendo a aproximadamente 15% do valor total de hardware. Este percentual está alinhado com práticas do mercado de automação industrial e reflete a complexidade da integração entre componentes físicos e sistemas de informação. A execução desses serviços em paralelo à entrega dos equipamentos permite otimizar o cronograma de implantação, reduzindo o tempo total de implementação do projeto.

---

## 2. Classificação por Categoria

Para facilitar a análise e o planejamento financeiro, os componentes e serviços foram organizados em categorias distintas: Hardware, Software, Serviços e Infraestrutura. Esta classificação permite uma visão estruturada dos investimentos necessários e facilita a gestão orçamentária do projeto, além de auxiliar na identificação de áreas que podem requerer atenção especial durante a aquisição e implementação.

### 2.1 Hardware

A categoria de hardware compreende todos os equipamentos físicos necessários para a implementação do sistema IoT, incluindo sensores, atuadores, controladores, gateways e equipamentos de rede. Estes componentes formam a base física do sistema e representam o maior investimento do projeto.

- Sensor de torque (4 un.) - R$ 72.000,00
- Sensor óptico/presença (12 un.) - R$ 30.000,00
- Sensor de temperatura PT100 (6 un.) - R$ 7.200,00
- Atuador pneumático (8 un.) - R$ 16.000,00
- Parafusadeira eletrônica (3 un.) - R$ 105.000,00
- PLC Siemens S7-1500 (3 un.) - R$ 66.000,00
- Gateway FIS-IoT (2 un.) - R$ 30.000,00
- Servidor IBM Power (1 un.) - R$ 95.000,00
- Switch industrial L3 (2 un.) - R$ 24.000,00

**Subtotal Hardware: R$ 445.200,00**

O hardware representa o maior investimento do projeto, totalizando R$ 445.200,00, o que corresponde a aproximadamente 79% do custo total de implementação. A seleção dos componentes foi realizada considerando a compatibilidade com os sistemas existentes da Volkswagen, a confiabilidade dos fornecedores e a adequação às necessidades específicas da linha de montagem de rodas e bancos.

### 2.2 Software

A categoria de software inclui as licenças e ferramentas necessárias para o funcionamento do sistema IoT. Muitas dessas soluções já estão incluídas no custo dos equipamentos de hardware, como é o caso do Node-RED no Gateway FIS-IoT e dos softwares de configuração dos PLCs. Esta abordagem otimiza os custos e simplifica a gestão de licenças.

- DB2 (incluído no servidor IBM Power) - R$3.500,00 apenas para a utilização nos aspectos das rodas e bancos, na linha de montagem. 
- Node-RED (incluído no Gateway FIS-IoT) - Incluído no custo do gateway (R$15.000,00)
- Software de configuração PLC (licenças básicas) - Incluído no custo do PLC (R$22.000,00)

> Nota: O escopo desta BOM foca em hardware e implementação física. Licenças de software adicionais podem ser necessárias conforme evolução do projeto.

O investimento em software é relativamente baixo quando comparado ao hardware, pois muitas soluções já estão integradas aos equipamentos adquiridos. O DB2 representa o maior custo individual nesta categoria, sendo calculado proporcionalmente ao uso específico do projeto. É importante considerar que licenças adicionais podem ser necessárias conforme o projeto evolui e novas funcionalidades são implementadas.

### 2.3 Serviços

Os serviços de implementação são essenciais para transformar os componentes adquiridos em um sistema funcional e integrado. Esta categoria inclui desde a instalação física dos equipamentos até a configuração e integração com os sistemas existentes, garantindo que o sistema IoT opere de forma eficiente e confiável.

- Instalação de sensores e atuadores - R$ 25.000,00
- Montagem de racks, painéis e infraestrutura - R$ 15.000,00
- Configuração de PLCs e rede industrial - R$ 18.000,00
- Configuração de Gateway FIS-IoT e servidor - R$ 15.458,00

**Subtotal Serviços: R$ 73.458,00**

Os serviços totalizam R$ 73.458,00, representando aproximadamente 13% do custo total de implementação. Este investimento é fundamental para garantir que todos os componentes sejam instalados corretamente, configurados adequadamente e integrados aos sistemas existentes da Volkswagen. A execução profissional desses serviços é crucial para o sucesso do projeto e para minimizar riscos operacionais.

### 2.4 Infraestrutura

A infraestrutura física compreende todos os materiais auxiliares necessários para a instalação e operação do sistema IoT, incluindo cabos, dutos, racks, patch panels e materiais de fixação. Estes componentes são essenciais para garantir a organização, segurança e manutenibilidade do sistema.

- Cabos industriais, patch panels, organizadores, dutos, racks e materiais de fixação - R$ 44.520,00

**Subtotal Infraestrutura: R$ 44.520,00**

A infraestrutura física representa R$ 44.520,00, correspondendo a aproximadamente 10% do valor de hardware principal. Este percentual está alinhado com práticas do mercado e garante que todos os componentes sejam instalados de forma adequada, com organização e segurança. A qualidade da infraestrutura é fundamental para a confiabilidade e manutenibilidade do sistema ao longo do tempo.

A classificação por categoria permite uma visão clara e estruturada dos investimentos necessários para a implementação do sistema IoT. O hardware representa a maior parcela do investimento, seguido pelos serviços de implementação e pela infraestrutura física. Esta organização facilita o planejamento financeiro e a gestão do projeto, permitindo identificar áreas que podem requerer atenção especial durante a execução.

---

## 3. Análise de Custo

Esta seção apresenta uma análise detalhada dos custos de implementação do sistema IoT, organizando os investimentos por categoria e fornecendo considerações importantes sobre disponibilidade de componentes e restrições logísticas. A análise visa fornecer uma base sólida para o planejamento financeiro e a tomada de decisões relacionadas à aquisição e implementação do projeto.

### 3.1 Custo total por categoria

Esta subseção apresenta o custo total de cada categoria de investimento, permitindo uma visão consolidada dos recursos necessários para a implementação do sistema IoT. A análise por categoria facilita o planejamento orçamentário e a identificação de áreas que podem requerer negociação ou ajustes.

- **Hardware (equipamentos principais)**  
  - Total: **R$ 445.200,00**  
  - Componentes: sensores, atuadores, parafusadeiras, PLCs, gateways, servidor e switches.

- **Infraestrutura (cabos, racks, insumos)**  
  - Total: **R$ 44.520,00**  
  - Aproximadamente **10%** do valor de hardware principal, cobrindo cabeamento, dutos, patch panels, racks e materiais auxiliares.

- **Serviços (instalação + configuração)**  
  - Total: **R$ 73.458,00**  
  - Aproximadamente **15%** do valor total de hardware (equipamentos + infraestrutura).

- **Software (licenças)**  
  - Total: **R$ 3.500,00**  
  - DB2 (proporcional ao uso no projeto de rodas e bancos).

- **Total geral estimado (Hardware + Infraestrutura + Serviços + Software)**  
  - **R$ 566.678,00**

> **Nota importante para cálculos da planilha:** O valor de **R$ 566.678,00** representa o **investimento inicial total** do projeto e será utilizado nos cálculos financeiros da planilha. Os custos de manutenção anual (estimados em R$ 50.212,00) **não serão incluídos** nos cálculos da planilha, pois representam custos recorrentes operacionais e não fazem parte do investimento inicial de implementação.

O custo total de implementação do sistema IoT é estimado em **R$ 566.678,00**, distribuído entre hardware (78,6%), serviços (13%), infraestrutura (7,9%) e software (0,6%). Esta distribuição está alinhada com práticas do mercado de automação industrial e reflete a complexidade e o escopo do projeto. É importante considerar que este valor representa uma estimativa baseada em pesquisa de mercado e pode variar conforme negociações com fornecedores e condições específicas de aquisição.

### 3.2 Considerações sobre disponibilidade

A disponibilidade dos componentes no mercado brasileiro é um fator crítico para o planejamento e execução do projeto. Esta subseção analisa a disponibilidade dos principais componentes, identificando aqueles com maior facilidade de aquisição e aqueles que podem requerer planejamento antecipado devido a prazos de entrega mais longos.

- Sensores, atuadores, PLCs Siemens, Festo e switches Huawei possuem **boa disponibilidade** no mercado brasileiro via distribuidores homologados.
- Itens como **servidor IBM Power** e **parafusadeiras Atlas Copco** tendem a ter **lead time maior** por dependerem de importação ou estoque sob encomenda.
- Para o projeto piloto, recomenda-se **planejamento antecipado** da compra dos itens de longo prazo (servidor, parafusadeiras, gateways FIS-IoT), integrando-os ao cronograma de implantação.

A análise de disponibilidade demonstra que a maioria dos componentes possui boa disponibilidade no mercado brasileiro através de distribuidores homologados. No entanto, itens de alto valor agregado e importados requerem planejamento cuidadoso devido aos prazos de entrega mais longos. O planejamento antecipado da aquisição desses componentes é essencial para garantir que não se tornem gargalos no cronograma de implantação do projeto.

### 3.3 Restrições logísticas (Brasil)

A implementação de sistemas IoT no Brasil enfrenta desafios logísticos específicos relacionados à importação de equipamentos, variação cambial e dependência de cadeias globais de suprimentos. Esta subseção identifica as principais restrições e riscos logísticos que podem impactar o projeto, fornecendo subsídios para o planejamento de contingências.

- Equipamentos de **alto valor agregado e importados** (sensores especiais, parafusadeiras, servidor IBM Power) estão sujeitos a:
  - Prazos maiores de entrega devido a transporte internacional e desembaraço aduaneiro.
  - **Variação cambial** que pode impactar o custo final em reais.
  - Necessidade de **estoque de segurança** para reduzir risco de parada de linha por falta de reposição.
- A existência de **fornecedores homologados no Brasil** (Siemens, Festo, Huawei, Keyence, SICK, etc.) mitiga parte do risco, mas não elimina a dependência de cadeias globais de suprimentos.

As restrições logísticas no Brasil, especialmente relacionadas à importação e variação cambial, representam riscos que devem ser considerados no planejamento do projeto. A existência de fornecedores homologados no país mitiga parte desses riscos, mas não os elimina completamente. Recomenda-se a manutenção de estoque de segurança para componentes críticos e a consideração de variações cambiais nas estimativas de custo, especialmente para itens importados de alto valor.

### 3.4 Custos de Manutenção

Além dos custos de aquisição e instalação, é fundamental considerar os custos de manutenção do sistema IoT ao longo de sua vida útil. Esta subseção apresenta uma estimativa dos custos recorrentes necessários para manter o sistema operacional, incluindo manutenção preventiva, corretiva e atualizações de software.

- **Manutenção preventiva de hardware** (sensores, atuadores, PLCs, gateways)
  - Estimativa anual: **R$ 22.260,00** (aproximadamente 5% do valor de hardware)
  - Inclui: calibração de sensores, limpeza, inspeção de conexões, testes de funcionamento
  - Periodicidade: semestral para componentes críticos, anual para demais

- **Manutenção de infraestrutura** (cabos, racks, switches)
  - Estimativa anual: **R$ 4.452,00** (aproximadamente 10% do valor de infraestrutura)
  - Inclui: inspeção de cabeamento, substituição de componentes desgastados, atualização de configurações de rede

- **Suporte técnico e atualizações de software**
  - Licença DB2 (anual): **R$ 3.500,00** (já considerado proporcionalmente)
  - Suporte técnico de fornecedores: **R$ 15.000,00/ano** (estimativa para suporte básico de PLCs, gateways e servidor)
  - Atualizações e patches de segurança: **R$ 5.000,00/ano**

- **Estoque de reposição** (componentes críticos)
  - Investimento inicial recomendado: **R$ 44.520,00** (aproximadamente 10% do valor de hardware)
  - Inclui: sensores de reserva, módulos de comunicação, componentes de rede

**Total estimado de manutenção anual: R$ 50.212,00**

Os custos de manutenção representam um investimento recorrente importante para garantir a continuidade e confiabilidade do sistema IoT. A estimativa anual de R$ 50.212,00 corresponde a aproximadamente 9% do custo inicial de implementação, valor alinhado com práticas do mercado de automação industrial. É recomendável a manutenção de um estoque de segurança para componentes críticos, reduzindo o risco de paradas não planejadas e garantindo a disponibilidade do sistema. A manutenção preventiva regular é essencial para maximizar a vida útil dos equipamentos e minimizar custos de manutenção corretiva.

A análise de custo apresentada fornece uma visão completa e estruturada dos investimentos necessários para a implementação do sistema IoT na linha de montagem da Volkswagen. O custo total de implementação (aquisição e instalação) é estimado em **R$ 566.678,00**, refletindo uma pesquisa de mercado cuidadosa e alinhada com práticas do setor. Este valor representa o investimento inicial total que será utilizado nos cálculos da planilha financeira. Além disso, os custos de manutenção anual estimados em **R$ 50.212,00** devem ser considerados no planejamento financeiro de longo prazo, porém não serão incluídos nos cálculos da planilha, pois representam custos operacionais recorrentes. As considerações sobre disponibilidade, restrições logísticas e manutenção fornecem subsídios importantes para o planejamento e a execução do projeto, permitindo a identificação antecipada de riscos e a elaboração de estratégias de mitigação.

---

## 4. Referências

<br><a name="ref1">[1]:</a> FORNECEDORES INDUSTRIAIS (Siemens; Atlas Copco; Festo; IBM; Keyence; SICK; Huawei). Catálogos de preço e fichas técnicas. Consultados para estimativa de custos de componentes industriais e soluções IoT.

<br><a name="ref2">[2]:</a> KUKLA, M.; KUKLA, K.; ŁOBOS, K. Low-Cost Digitalization Solution through Scalable IIoT. Applied Sciences, v. 12, n. 17, p. 8571, 2022.

<br><a name="ref3">[3]:</a> VOLKSWAGEN. Documentação interna do projeto. Arquitetura-IoT-Projeto.md. Sprint 2 – Seção de especificações técnicas e custos de componentes.
