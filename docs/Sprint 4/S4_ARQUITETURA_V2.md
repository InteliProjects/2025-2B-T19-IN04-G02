
# S4_BOM.md

## Informações Gerais
- Este arquivo deve estar dentro da pasta "Docs de Negócios" do GitHub do Grupo, dedicada a esta Sprint: "Sprint 4"
- Mantenha a consistência terminológica com o TAPI
- Insira as figuras como .png e tabelas no próprio .md
- Cite obrigatoriamente as fontes usadas ao longo do texto – se houver, em uma seção de "Referências" ao final do arquivo. Para isso, utilize as normas ABNT ou APA

## 1. Arquitetura IoT

A versão refinada da arquitetura IoT (Versão 2) foi desenvolvida após a validação inicial de requisitos e uma análise aprofundada da disponibilidade de insumos no mercado nacional. O foco desta revisão foi garantir a viabilidade técnica e logística da solução no cenário brasileiro, substituindo componentes meramente conceituais por especificações com cadeia de suprimentos ativa no país e suporte técnico local consolidado. A arquitetura mantém seu objetivo inixl de coletar, transmitir e analisar dados em tempo real, mas agora alicerçada em uma infraestrutura capaz de suportar a operação contínua da linha de montagem.

### 1.1 Matriz de Seleção e Disponibilidade de Componentes

&emsp; A tabela a seguir detalha a revisão dos componentes da arquitetura, priorizando a consolidação de fornecedores e a robustez da infraestrutura de suporte no Brasil.

| Componente | Especificação | Justificativa Técnica e Logística |
| :--- | :--- | :--- |
| **Sensor de Torque** | Atlas Copco Power Focus 6000 / Tensor STB | Adoção do ecossistema único Atlas Copco. A marca possui *Service Center* em Barueri-SP e estoque local, eliminando a necessidade de sensores externos (HBM) e simplificando a calibração e manutenção. |
| **Sensor Óptico** | Keyence Série FS-N41 | Equipamento homologado com suporte técnico direto da Keyence Brasil. Alta precisão para detecção de peças pequenas e disponibilidade de reposição rápida (D+2) para a região Sudeste. |
| **Sensor de Presença** | SICK WTB4-3 (Fotoelétrico) | Componente padrão de mercado com ampla rede de distribuição nacional. Facilita a aquisição imediata sem trâmites complexos de importação direta. |
| **PLC (Controlador)** | Siemens S7-1500 | Mantido como padrão global da Volkswagen. A alta disponibilidade de especialistas e peças de reposição no Brasil mitiga riscos de obsolescência ou falta de suporte. |
| **Gateway IoT** | **Dell Edge Gateway 3200 ou Advantech UNO** | Substituição de especificação genérica por hardware industrial *fanless*, homologado pela ANATEL e resistente a vibração/temperatura, com suporyr direto no Brasil. |
| **Energia** | **UPS Industrial (Nobreak)** | Adicionado para garantir a integridade dos dados e do *shutdown* seguro do Gateway em caso de oscilações na rede elétrica local. |

### 1.2 Estratégia de Consolidação e Conectividade

&emsp; A mudança mais significativa na arquitetura foi a **eliminação da camada intermediária de aquisição de dados (DAQ)** para o torque. No desenho original (v1), os sensores HBM exigiam módulos conversores analógico-digitais dedicados para tratar o sinal antes de enviá-lo ao Gateway. Essa abordagem aumentava a latência e introduzia pontos de falha adicionais no painel.

&emsp; Na arquitetura refinada, adotou-se uma **topologia de borda inteligente**. As controladoras das parafusadeiras (*Atlas Copco Power Focus*) atuam agora como *Edge Devices*, processando a curva de torque localmente e enviando apenas o dado estruturado (OK/NOK e valor final) diretamente ao PLC ou Gateway via protocolo *Profinet* ou *Open Protocol*. Isso simplifica drasticamente o cabeamento, reduz o processamento necessário no servidor central e garante que o dado de qualidade seja gerado na fonte com precisão digital, sem perdas por conversão.

&emsp; Outra alteração estrutural foi a inclusão de **redundância na camada física de rede**. Diferente da v1, que dependia exclusivamente da infraestrutura cabeada da planta, a v2 incorpora *gateways* com capacidade de *failover* para 4G. Isso altera o fluxo de dados em situações de contingência: caso o *switch* principal falhe, o tráfego MQTT é automaticamente roteado para a interface celular, garantindo que a "visibilidade" do chão de fábrica nunca seja perdida.

## 2. Análise de Viabilidade Econômica e Custos

### 2.1 Metodologia de Precificação

&emsp; A precificação foi ajustada para refletir o conceito de Custo Nacionalizado. Diferente de uma conversão cambial simples, esta metodologia incorpora a carga tributária brasileira, incluindo Imposto de Importação, IPI, ICMS e PIS/COFINS, além dos custos logísticos de nacionalização. A estratégia de aquisição prioriza distribuidores nacionais ou subsidiárias locais dos fabricantes globais. Essa abordagem permite que o faturamento seja realizado em Reais (BRL) e possibilita a negociação de prazos de pagamento estendidos, o que é fundamental para preservar o fluxo de caixa do projeto durante a fase de implantação.

### 2.2 Estimativa de Investimento (CAPEX)

&emsp; Os valores apresentados abaixo são estimativas técnicas para composição orçamentária, considerando a incidência de impostos e o licenciamento de software inicial necessário para a operação.

| Componente | NCM Típica | Custo Estimado Unitário (R$) | Notas de Composição |
| :--- | :--- | :--- | :--- |
| **Controladora de Torque** | 8467.99.00 | **R$ 45.000,00** | Hardware + Licença de Software (FMS). Faturamento local Atlas Copco Brasil. |
| **Ferramenta de Aperto** | 8467.29.99 | **R$ 28.000,00** | Ferramenta inteligente cabeada. Inclui calibração inicial RBC. |
| **Sensor Óptico Laser** | 9031.49.90 | **R$ 4.200,00** | Preço impactado por alta carga tributária de importação (~80% sobre FOB). |
| **Sensor de Presença** | 8536.50.90 | **R$ 650,00** | Item de prateleira em distribuidores nacionais. Entrega imediata. |
| **PLC Siemens S7-1500** | 8537.10.20 | **R$ 28.500,00** | Kit CPU + I/O. Considera desconto corporativo VW, acrescido de impostos locais. |
| **Gateway IoT Industrial** | 8471.50.10 | **R$ 18.000,00** | Hardware robustecido com TPM 2.0 e slot para SIM Card 4G. |
| **Infraestrutura (Switch/UPS)**| 8517.62.59 | **R$ 16.000,00** | Switch L3 Gerenciável + UPS Industrial 2kVA. |

### 2.3 Impacto no Fluxo de Caixa

&emsp; A decisão estratégica de utilizar fornecedores com presença local traz vantagens financeiras tangíveis para a viabilidade do projeto. Primeiramente, elimina-se a necessidade de abertura de cartas de crédito internacionais e o adiantamento de capital em moeda estrangeira, práticas comuns em importações diretas que penalizam o caixa da empresa antes mesmo do recebimento do ativo.

&emsp; Além disso, ao alinhar os prazos de pagamento (30, 60 e 90 dias) com o cronograma de entrega e instalação, a empresa consegue preservar seu capital de giro. Outro benefício direto é a redução do capital imobilizado em estoque de peças de reposição. Como itens como sensores SICK e componentes Atlas Copco estão disponíveis em armazéns na Grande São Paulo, a Volkswagen pode operar com um estoque de segurança reduzido, transferindo parte da responsabilidade logística para o distribuidor parceiro.

## 3. Arquitetura no Contexto Administrativo e SLAs

&emsp; No contexto deste projeto, a arquitetura transcende o desenho técnico e atua como um instrumento contratual que define os níveis de serviço (SLA - Service Level Agreement) esperados. Ela estabelece os critérios de aceitação e desempenho que garantem que o sistema atenda à criticidade da linha de montagem.

### 3.1 Níveis de Serviço (SLA) Baseados na Criticidade do Cliente

&emsp; A arquitetura classifica os componentes e possíveis incidentes em níveis de serviço hierárquicos, determinando tempos máximos de resposta e solução para mitigar impactos na produção e na tomada de decisão via dashboard.

&emsp; O Nível 1 (Crítico) abrange falhas que impedem o registro de dados de segurança ou causam parada de linha, como problemas no PLC, Gateway ou na Controladora de Torque. Nesses casos, onde o dashboard de gestão fica "cego" ou desatualizado, a arquitetura exige redundância de hardware (UPS e 4G) e impõe ao fornecedor um atendimento remoto em até 30 minutos, com presença *on-site* obrigatória em até 4 horas se não houver solução, visando uma disponibilidade de 99,9%.

&emsp; O Nível 2 (Alto) refere-se à degradação do monitoramento, como falhas em sensores auxiliares ou lentidão na atualização de dados. Embora a produção continue, métricas de eficiência perdem precisão temporária. Para este cenário, o Gateway deve possuir *buffer* local de dados e a solução deve ocorrer em até 24 horas (D+1), utilizando o estoque local de reposição.

&emsp; Por fim, o Nível 3 (Baixo) trata de manutenções planejadas, erros visuais em relatórios históricos ou calibrações preventivas, que devem ser endereçadas nas janelas de manutenção programada ou nas próximas *sprints* de desenvolvimento.

### 3.2 Matriz de Responsabilidades Técnicas

&emsp; Para assegurar a operação contínua do dashboard e dos sensores, as responsabilidades foram mapeadas de forma clara. Ao Fornecedor de Hardware cabe garantir a entrega, calibração certificada e substituição ágil de peças defeituosas dentro do SLA estipulado. A Equipe de Projeto assume a responsabilidade pelo software, garantindo a integridade dos fluxos no Node-RED, a disponibilidade do banco de dados e a precisão das visualizações no Grafana. Por fim, a TI e Manutenção da VW são responsáveis por prover e manter a infraestrutura de base, incluindo rede, energia elétrica estabilizada e a segurança física dos dispositivos instalados na planta.

## 4. Diagrama da Arquitetura Atual

&emsp; O diagrama a seguir ilustra a arquitetura técnica atualizada, destacando visualmente a inclusão dos elementos de proteção elétrica (UPS), a redundância de conectividade e o fluxo consolidado de dados para o dashboard.

<p align="center">
    <em>Versão 2 da arquitetura</em> <br>
    <img src="../../assets/sprint4/diagramav2.png" width="1200"> <br>
    <em>Autoria própria (2025)</em>
</p>

## 5. Adaptação ao Contexto Brasileiro e Mitigação de Riscos

&emsp; A implementação de sistemas de IoT industrial no Brasil exige adaptações específicas na arquitetura para lidar com desafios locais, como instabilidade na infraestrutura básica e rigorosas regulações de segurança.

### 5.1 Infraestrutura: Energia e Conectividade
&emsp; A rede elétrica industrial brasileira apresenta uma incidência de oscilações e transientes superior aos padrões europeus. Ainda, foi dito pelo parceiro que existem situações que há queda de energia, fazendo com que a linha de montagem fique paralisada. Para mitigar esse risco, foi incorporado à arquitetura um UPS Online de Dupla Conversão dedicado a alimentar o Gateway IoT e os equipamentos de rede da célula. Essa medida é crucial para evitar o desligamento abrupto que poderia corromper os bancos de dados locais e interromper a coleta de informações.

&emsp; Paralelamente, considerando a possibilidade de falhas na infraestrutura de fibra óptica ou cabeamento estruturado, o Gateway especificado deve possuir capacidade de failover automático para 4G/LTE. Caso a conexão principal seja interrompida, o sistema comuta automaticamente para a rede móvel, garantindo que o dashboard de monitoramento continue recebendo dados críticos de produção e estoque sem interrupções.

### 5.2 Conformidade Regulatória e Segurança
&emsp; Do ponto de vista regulatório, a arquitetura v2 veta estritamente o uso de equipamentos de rádio não homologados, exigindo que todos os dispositivos sem fio possuam o selo da ANATEL. Isso elimina riscos legais de multas e previne interferências técnicas na planta. Em relação à segurança operacional, a integração dos atuadores respeita rigorosamente a norma NR-12. O desenho do sistema garante que os sinais de segurança física, como cortinas de luz, tenham prioridade absoluta e direta no hardware sobre quaisquer comandos remotos enviados pelo sistema IoT.

&emsp; Por fim, abordando a segurança patrimonial e logística, a arquitetura estabelece que o transporte de componentes críticos e de alto valor agregado (como PLCs e Gateways) deve ser realizado exclusivamente por transportadoras que utilizem sistemas de rastreamento via satélite e gerenciamento de risco, assegurando a chegada segura dos insumos à planta diante do cenário de segurança pública nacional.

## 6. Benefícios Operacionais e Impacto no Processo 

&emsp; Os benefícios apresentados nesta seção são consequências diretas das alterações arquiteturais realizadas na v2. A transição de um modelo conceitual para uma arquitetura "tropicalizada" e consolidada gera ganhos mensuráveis de disponibilidade e confiabilidade que não existiam na proposta original.

### 6.1 Aumento da Disponibilidade (Uptime) pela Cadeia Local
&emsp; A substituição de sensores proprietários importados por componentes de mercado local (Atlas Copco/SICK) impacta diretamente o **Tempo Médio de Reparo (MTTR)**. Na arquitetura v1, a falha de um sensor crítico poderia paralisar a coleta de dados por semanas devido aos trâmites alfandegários. Com a arquitetura refinada v2, a reposição ocorre em horas ou dias (D+1), garantindo que o sistema de monitoramento opere com disponibilidade próxima a 99,9%. Isso assegura que a tomada de decisão no chão de fábrica seja sempre baseada em dados atuais, eliminando "apagões" de informação.

### 6.2 Integridade de Dados em Cenários de Falha (Resiliência)
&emsp; A inclusão do **UPS Industrial** e do **Failover 4G** resolve um problema crítico da v1: a perda de dados durante oscilações de infraestrutura. Com a nova arquitetura, mesmo que a planta sofra um *blackout* parcial ou corte de fibra, o Gateway continua operando e transmitindo os últimos pacotes de produção via rede celular. Isso garante a **integridade sequencial dos dados de rastreabilidade**, impedindo que veículos sejam liberados sem o registro digital de torque e peças, o que é vital para a conformidade da qualidade assegurada.

### 6.3 Simplificação da Manutenção e Redução de Erros
&emsp; Ao eliminar a camada intermediária de conversão A/D (sensores HBM) e consolidar a leitura na controladora da ferramenta, a arquitetura v2 removeu complexidade desnecessária do sistema. Menos hardware intermediário significa menos pontos de falha e menos interfaces para calibrar. Para a equipe de operação, isso se traduz em diagnósticos mais rápidos: se o dado não chega, o problema está isolado na ferramenta ou na rede, sem a ambiguidade de módulos conversores terceiros. Essa simplificação aumenta a confiabilidade geral da automação e reduz a carga cognitiva sobre os técnicos de manutenção.

### Referências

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
