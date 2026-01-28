# S1 – Matriz de Riscos e Oportunidades

## Contexto Geral

&emsp; A **Matriz de Riscos**, ou **Matriz de Probabilidade e Impacto**, é uma ferramenta de **gestão de riscos** que permite identificar, avaliar e priorizar eventos com base em duas dimensões: **probabilidade de ocorrência** e **impacto sobre os objetivos do projeto**.  

&emsp; Conforme descrito por *Ferramentas da Qualidade*[[1]](#ref1), essa matriz facilita a **visualização dos riscos de forma clara e precisa**, auxiliando na **tomada de decisão** e na **definição de medidas preventivas**. Sua natureza gráfica permite identificar rapidamente quais riscos exigem maior atenção e quais possuem impacto reduzido.  

&emsp; A matriz de riscos e oportunidades foi elaborada considerando a implementação da solução IoT para o monitoramento e rastreabilidade do consumo de componentes (rodas e bancos) na linha de montagem da Volkswagen do Brasil. O objetivo é identificar, avaliar e mitigar os principais *riscos técnicos, operacionais e estratégicos, bem como destacar* **oportunidades de valor** associadas à digitalização e automação dos processos.


## Escala de Avaliação

&emsp; A matriz adota uma *escala de 1 a 5* tanto para *Probabilidade* quanto para *Impacto*, permitindo uma classificação mais sensível e detalhada dos riscos.

### Probabilidade 
| Valor | Descrição | Interpretação prática |
|:------:|------------|-----------------------|
| *10%* | Evento improvável | Risco praticamente inexistente |
| *30%* | Pode ocorrer raramente | Risco eventual |
| *50%* | Pode ocorrer ocasionalmente | Risco previsível, mas não frequente |
| *70%* | Ocorre com frequência moderada | Já aconteceu em contextos similares |
| *90%* | Quase certo de ocorrer | Risco recorrente ou inerente à operação |

### Impacto 
| Valor | Descrição | Interpretação prática |
|:------:|------------|-----------------------|
| *1 – Muito Baixo* | Efeito insignificante | Sem impacto relevante no projeto |
| *2 – Baixo* | Pequeno impacto | Pequeno retrabalho ou custo adicional |
| *3 – Médio* | Impacto moderado | Causa atraso ou perda parcial de dados |
| *4 – Alto* | Impacto significativo | Interrompe uma etapa ou causa perda operacional |
| *5 – Muito Alto* | Impacto crítico | Paralisa o projeto ou compromete entregas |

## 1. Riscos

&emsp; A matriz tem como finalidade **identificar, classificar e mitigar riscos técnicos e operacionais** que possam comprometer o desempenho e a integridade do projeto. A figura a seguir apresenta a **disposição gráfica dos riscos**, conforme sua **probabilidade de ocorrência** e **nível de impacto**.

<div align="center">
  <sub>Imagem 1: Matriz de Risco</sub><br>
  <img src="../../assets/sprint2/Riscos.png" width="100%" 
  alt="SWOT"><br>
  <sup>Riscos</sup>
</div> <br><br>

&emsp; A seguir são descritos os principais riscos representados na matriz, considerando a **probabilidade de ocorrência (%)**, o **impacto técnico e operacional**, e as **ações de mitigação correspondentes**.

### **R1 – Integração com sistemas logísticos existentes**
- **Ameaça:** dificuldades em conectar o novo sistema com as plataformas de logística já utilizadas podem gerar falhas na troca de informações.  
- **Probabilidade:** 90%  
- **Impacto:** Muito Alto  
- **Classificação:** Crítico  
- **Mitigação:** realizar testes antes da integração completa, ajustar os formatos de dados e acompanhar os resultados para garantir que todas as conexões funcionem corretamente.

### **R2 – Atrasos na montagem e implantação**
- **Ameaça:** imprevistos durante a montagem dos sensores e componentes podem atrasar o cronograma do projeto.  
- **Probabilidade:** 70%  
- **Impacto:** Alto  
- **Classificação:** Alto  
- **Mitigação:** aplicar controle automatizado de cronograma, prever buffers de tempo em atividades críticas e manter plano de contingência para reposição de componentes e ajustes técnicos.

### **R3 – Falhas na comunicação entre sensores e API**
- **Ameaça:** instabilidade de rede ou falhas de transmissão podem causar perda de dados entre os sensores e o sistema principal.  
- **Probabilidade:** 70%  
- **Impacto:** Alto  
- **Classificação:** Alto  
- **Mitigação:** testar diferentes tipos de conexão, registrar os dados localmente antes do envio e acompanhar o desempenho da comunicação durante a operação.

### **R4 – Instabilidade ou falha no provedor em nuvem**
- **Ameaça:** possíveis falhas no serviço de nuvem podem causar lentidão ou até impedir o acesso temporário ao sistema.  
- **Probabilidade:** 50%  
- **Impacto:** Moderado  
- **Classificação:** Moderado  
- **Mitigação:** escolher provedores confiáveis, garantir que o sistema tenha uma forma de backup ativa e acompanhar o desempenho com verificações regulares para evitar paradas inesperadas.

### **R5 – Falhas na segurança de dados**
- **Ameaça:** erros ou brechas de segurança podem permitir o acesso indevido a informações importantes do sistema.  
- **Probabilidade:** 35%  
- **Impacto:** Alto  
- **Classificação:** Moderado-Alto  
- **Mitigação:** proteger o sistema com senhas seguras, realizar cópias de segurança frequentes e revisar periodicamente os acessos e permissões.

### **R6 – Atraso na entrega de componentes**
- **Ameaça:** problemas com fornecedores podem atrasar a chegada de peças e componentes necessários para o funcionamento do sistema.  
- **Probabilidade:** 40%  
- **Impacto:** Moderado  
- **Classificação:** Moderado  
- **Mitigação:** estabelecer contratos com fornecedores secundários, manter estoque técnico mínimo e priorizar a aquisição antecipada de itens críticos.

### **R7 – Custos elevados de manutenção em nuvem**
- **Ameaça:** o uso contínuo de recursos de nuvem pode gerar custos maiores do que o previsto no orçamento inicial.  
- **Probabilidade:** 30%  
- **Impacto:** Baixo  
- **Classificação:** Baixo  
- **Mitigação:** acompanhar os gastos mensais, ajustar o uso conforme a demanda e buscar alternativas que mantenham o custo sob controle.

### **R8 – Falta de alinhamento e divergência de responsabilidades**
- **Ameaça:** indefinições de papel ou divergência entre membros podem gerar retrabalho, atrasos e queda de produtividade.  
- **Probabilidade:** 50%  
- **Impacto:** Médio  
- **Classificação:** Moderado  
- **Mitigação:** aplicar o quadro RACI para definir responsabilidades; realizar reuniões semanais de alinhamento e feedback coletivo quinzenal.  

### **R9 – Sobrecarga de tarefas e desmotivação**
- **Ameaça:** concentração de responsabilidades em poucos integrantes pode causar sobrecarga, estresse e redução de engajamento.  
- **Probabilidade:** 40%  
- **Impacto:** Alto  
- **Classificação:** Moderado-Alto  
- **Mitigação:** redistribuir atividades entre sprints, revisar prioridades semanalmente e estimular colaboração em pares para dividir o aprendizado e esforço.  


&emsp; A análise de riscos permitiu identificar os principais pontos que podem afetar o andamento e o funcionamento do sistema. Os riscos mais relevantes estão ligados à **integração com sistemas já existentes**, à **comunicação entre sensores** e à **implantação da infraestrutura**, que exigem maior atenção durante a execução.  

&emsp; As medidas propostas buscam **prevenir falhas técnicas e evitar atrasos**, garantindo que o produto final opere de forma estável e segura. Com o acompanhamento contínuo e o planejamento adequado, é possível **reduzir significativamente os impactos** e manter o **projeto dentro do prazo e da qualidade esperada**.

## 2. Oportunidades

&emsp; A matriz apresentada a seguir destaca as **principais oportunidades identificadas**, classificadas de acordo com sua **probabilidade de ocorrência** e **impacto positivo estimado**, servindo como base para o **planejamento de expansão e inovação tecnológica** do projeto.

<div align="center">
  <sub>Imagem 1: Matriz de Risco</sub><br>
  <img src="../../assets/sprint2/Oportunidades.png" width="100%" 
  alt="SWOT"><br>
  <sup>Oportunidades</sup>
</div> <br><br>

&emsp; As oportunidades a seguir foram classificadas de acordo com sua probabilidade e impacto, e descrevem como podem ser aproveitadas para gerar valor e resultados positivos ao produto final.

### **O1 – Melhoria da rastreabilidade logística**
- **Oportunidade:** o sistema pode ampliar o controle e o acompanhamento das operações logísticas, garantindo maior precisão no rastreamento de dados e materiais.  
- **Probabilidade:** 90%  
- **Impacto:** Muito Alto  
- **Classificação:** Crítica  
- **Ação:** ampliar o uso de sensores inteligentes e integrar o sistema a diferentes pontos da cadeia de logística para garantir informações em tempo real.

### **O2 – Otimização operacional e redução de custos**
- **Oportunidade:** a automação e o monitoramento digital podem reduzir desperdícios e retrabalhos, melhorando a eficiência das atividades e diminuindo custos.  
- **Probabilidade:** 70%  
- **Impacto:** Alto  
- **Classificação:** Alta  
- **Ação:** utilizar os dados coletados para identificar gargalos operacionais e direcionar melhorias contínuas no processo.

### **O3 – Melhoria na integração entre sistemas corporativos**
- **Oportunidade:** a implementação de um sistema integrado favorece a comunicação entre plataformas diferentes, tornando o fluxo de informações mais rápido e seguro.  
- **Probabilidade:** 50%  
- **Impacto:** Alto  
- **Classificação:** Moderada-Alta  
- **Ação:** padronizar o formato dos dados e criar rotinas de sincronização entre sistemas para garantir a consistência das informações.

### **O4 – Expansão para outras plantas do grupo**
- **Oportunidade:** o sistema desenvolvido pode ser adaptado para uso em outras unidades da organização, ampliando o alcance e o retorno do investimento.  
- **Probabilidade:** 40%  
- **Impacto:** Alto  
- **Classificação:** Moderada  
- **Ação:** documentar o processo de implantação e manter o sistema modular, facilitando sua replicação em novas plantas industriais.

### **O5 – Desenvolvimento de competências em Arquitetura IoT**
- **Oportunidade:** o projeto oferece aprendizado prático em sensores, gateways, protocolos e integração industrial.  
- **Probabilidade:** 90%  
- **Impacto:** Alto  
- **Classificação:** Alta  
- **Ação:** promover workshops internos sobre arquitetura IoT; distribuir responsabilidades técnicas (camadas e protocolos) entre os membros de forma equilibrada.  

### **O6 – Experiência em gestão e comunicação corporativa**
- **Oportunidade:** o trabalho em equipe com papéis definidos simula um ambiente organizacional real.  
- **Probabilidade:** 70%  
- **Impacto:** Alto  
- **Classificação:** Alta  
- **Ação:** aplicar práticas ágeis (daily, review e retrospectiva), preparar apresentações executivas e desenvolver relatórios técnicos didáticos.  


&emsp; A análise de oportunidades mostra o **potencial de crescimento e inovação** que o projeto pode gerar além da sua aplicação inicial. Essas oportunidades fortalecem o impacto positivo do projeto, evidenciando que, além de atender às necessidades atuais, o sistema possui **capacidade de evolução contínua**, acompanhando as transformações tecnológicas e as demandas do mercado.

## 3. Quadro RACI

&emsp; O **Quadro RACI** é uma ferramenta clássica de **gestão de papéis e responsabilidades**, amplamente utilizada em projetos corporativos e acadêmicos para **clarear as funções de cada membro da equipe** em relação às atividades e entregas planejadas.  
Segundo o *Project Management Institute*[[2]](#ref2), a definição estruturada de papéis é um dos pilares da **matriz de responsabilidades** do *Project Management Body of Knowledge*, sendo fundamental para reduzir ambiguidades e garantir a **coordenação eficiente das tarefas**.

&emsp; A sigla **RACI** representa os quatro tipos de envolvimento possíveis em uma atividade:
- **R – Responsible (Responsável):** quem executa a tarefa e garante sua entrega.  
- **A – Accountable (Aprovador):** quem aprova ou responde pelo resultado final da atividade.  
- **C – Consulted (Consultado):** quem fornece suporte técnico ou informações relevantes.  
- **I – Informed (Informado):** quem deve ser comunicado sobre o progresso ou conclusão.  
 
&emsp; No contexto do projeto **Volkswagen FIS-IoT**, a adoção do framework RACI contribui para mitigar riscos humanos identificados na matriz (como **R8 – Divergência de responsabilidades** e **R9 – Sobrecarga de tarefas**) e para **estruturar a colaboração entre áreas técnicas, administrativas e acadêmicas**.

| Entregável / Atividade Principal | Responsável (R) | Aprovador (A) | Consultado (C) | Informado (I) |
|----------------------------------|-----------------|----------------|----------------|----------------|
| **Levantamento de requisitos IoT** | Alice | Prof. Orientador | Time completo | Stakeholders |
| **Diagrama de Arquitetura FIS-IoT** | Aira | Prof. Orientador | Katz | Time |
| **Prototipagem de sensores e gateways** | Aira | Alice | Rui | Time |
| **Implementação de protocolos de comunicação (MQTT/TCP/IP)** | Leon | Katz | Aira | Time |
| **Desenvolvimento do relatório técnico e documentação** | Katz | Aira | Alice | Time |
| **Validação e testes de integração** | Rapha | Alice | Katz | Time |
| **Revisão de segurança e confiabilidade dos dados** | Rui | Leon | Rapha | Time |
| **Apresentação executiva e defesa do projeto** | Equipe NaN | Prof. Orientador | — | Avaliadores |
| **Gestão de equipe e acompanhamento de sprints** | Scrum Master | Prof. Orientador | Aira | Time |
| **Comunicação e interface com stakeholders** | Alice | Prof. Orientador | Leon | Time |
| **Gestão de conhecimento e aprendizado técnico (workshops IoT)** | Rapha | Alice | Leon | Time |

&emsp; A definição clara de papéis por meio do quadro RACI fortalece a **governança interna** do projeto e reduz os riscos de **atrasos, sobreposição de tarefas e desalinhamentos**. Com isso, o time passa a operar de maneira colaborativa e estruturada, garantindo **eficiência na execução** e **aprendizado coletivo** ao longo das etapas do desenvolvimento.


## 4. Conclusão

#### Riscos

|    #   | Título                                                  | Descrição                                                                                                                                                        |  Tipo de Risco |  Probabilidade |     Impacto    |      Grau / Intensidade     | Resposta ao Risco | Plano de Ação                                                                                                                                                                                                       | Data de Identificação |    Responsável   |
| :----: | :------------------------------------------------------ | :--------------------------------------------------------------------------------------------------------------------------------------------------------------- | :------------: | :------------: | :------------: | :-------------------------: | :---------------: | :------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | :-------------------: | :--------------: |
| **R1** | Integração com Sistemas Logísticos Existentes           | Dificuldades na integração entre o novo sistema e as plataformas logísticas já utilizadas podem gerar falhas na troca de informações e inconsistências de dados. |     Ameaça     | Muito Alta (5) | Muito Alto (5) |    Crítico (9) / Vermelho   |      Mitigar      | 1. Realizar testes antes da integração completa. <br> 2. Ajustar formatos de dados e protocolos de comunicação. <br> 3. Acompanhar os resultados e logs para garantir que todas as conexões funcionem corretamente. |     Empresa define    |    Volkswagen    |
| **R2** | Atrasos na Montagem e Implantação                       | Imprevistos durante a montagem dos sensores e componentes podem atrasar o cronograma geral do projeto e impactar entregas subsequentes.                          |     Ameaça     |    Alta (4)    |    Alto (4)    |      Alto (8) / Laranja     |      Mitigar      | 1. Aplicar controle automatizado de cronograma. <br> 2. Prever buffers de tempo para atividades críticas. <br> 3. Manter plano de contingência para reposição de componentes.                                       |     Empresa define    |    Volkswagen    |
| **R3** | Falhas na Comunicação entre Sensores e API              | Instabilidade de rede ou falhas de transmissão podem causar perda ou atraso de dados entre os sensores e o sistema principal.                                    |     Ameaça     |    Alta (4)    |    Alto (4)    |      Alto (8) / Laranja     |      Mitigar      | 1. Testar diferentes tipos de conexão (MQTT, TCP). <br> 2. Implementar buffer local no gateway. <br> 3. Monitorar desempenho de comunicação e logs de erro.                                                         |     Empresa define    |    Volkswagen    |
| **R4** | Instabilidade ou Falha no Provedor em Nuvem             | Falhas no provedor de nuvem podem gerar lentidão, perda de dados temporária ou indisponibilidade do sistema.                                                     |     Ameaça     |    Média (3)   |  Moderado (3)  |    Moderado (6) / Amarelo   |      Mitigar      | 1. Selecionar provedores com alta disponibilidade. <br> 2. Garantir plano de backup ativo e replicação de dados. <br> 3. Acompanhar desempenho com verificações regulares.                                          |     Empresa define    |    Volkswagen    |
| **R5** | Falhas na Segurança de Dados                            | Brechas de segurança ou erros de configuração podem permitir acesso indevido a informações sensíveis.                                                            |     Ameaça     |    Baixa (2)   |    Alto (4)    | Moderado-Alto (6) / Amarelo |      Mitigar      | 1. Proteger o sistema com senhas fortes e autenticação reforçada. <br> 2. Realizar cópias de segurança periódicas. <br> 3. Revisar permissões e acessos a cada sprint.                                              |     Empresa define    |    Volkswagen    |
| **R6** | Atraso na Entrega de Componentes                        | Problemas com fornecedores podem atrasar a entrega de sensores, controladores ou outros equipamentos críticos.                                                   |     Ameaça     |    Média (3)   |    Médio (3)   |    Moderado (6) / Amarelo   |      Mitigar      | 1. Estabelecer contratos com fornecedores secundários. <br> 2. Manter estoque técnico mínimo. <br> 3. Antecipar aquisições de itens críticos.                                                                       |     Empresa define    |    Volkswagen    |
| **R7** | Custos Elevados de Manutenção em Nuvem                  | O uso contínuo de serviços em nuvem pode gerar custos superiores ao previsto no orçamento do projeto.                                                            |     Ameaça     |    Baixa (2)   |    Baixo (2)   |      Baixo (4) / Verde      |      Mitigar      | 1. Monitorar gastos mensais e ajustar uso conforme demanda. <br> 2. Otimizar armazenamento e processamento. <br> 3. Avaliar planos e alternativas de custo-benefício.                                               |     Empresa define    |    Volkswagen    |
| **R8** | Falta de Alinhamento e Divergência de Responsabilidades | Indefinições de papéis e falhas na comunicação interna podem gerar retrabalho, atrasos e perda de produtividade.                                                 | Organizacional |    Média (3)   |    Médio (3)   |    Moderado (6) / Amarelo   |      Mitigar      | 1. Aplicar o quadro RACI atualizado. <br> 2. Realizar reuniões semanais de alinhamento. <br> 3. Conduzir feedbacks quinzenais para ajustar funções.                                                                 |        Sprint 3       | Scrum Master NaN |
| **R9** | Sobrecarga de Tarefas e Desmotivação                    | Concentração de responsabilidades em poucos membros pode causar sobrecarga, estresse e queda de engajamento.                                                     | Organizacional |    Média (3)   |    Alto (4)    | Moderado-Alto (7) / Laranja |      Mitigar      | 1. Redistribuir atividades entre sprints. <br> 2. Revisar prioridades semanalmente. <br> 3. Estimular colaboração em pares para dividir carga e aprendizado.                                                        |        Sprint 3       | Scrum Master NaN |

#### Oportunidades

| # | Título | Descrição | Tipo | Probabilidade | Impacto | Grau / Intensidade | Resposta | Ação de Aproveitamento | Data de Identificação | Responsável |
|:--:|:--------|:------------|:------|:----------------:|:-----------:|:--------------------:|:------------:|:------------------|:----------------:|:--------------|
| **O1** | Melhoria da Rastreabilidade Logística | O sistema aumenta o controle de movimentação e garante rastreabilidade em tempo real. | Oportunidade | Alta (4) | Muito Alto (5) | Crítica (9) / Verde Escuro | Explorar | 1. Integrar sensores inteligentes e dashboards FIS para rastreamento contínuo. | Empresa define | Time de IoT Volkswagen |
| **O2** | Otimização Operacional e Redução de Custos | A automação reduz retrabalhos e melhora a eficiência produtiva. | Oportunidade | Média-Alta (3) | Alto (4) | Alta (7) / Verde | Explorar | 1. Usar dados IoT para identificar gargalos e propor melhorias na montagem. | Empresa define | Volkswagen |
| **O3** | Melhoria na Integração entre Sistemas Corporativos | APIs padronizadas otimizam o fluxo de informações e a interoperabilidade. | Oportunidade | Média (3) | Alto (4) | Moderada-Alta (7) / Verde | Melhorar | 1. Adotar padrões MQTT e REST unificados e automatizar sincronizações. | Após validação inicial | Volkswagen (Dev IoT) |
| **O4** | Expansão para Outras Plantas do Grupo | O sistema pode ser replicado em novas unidades produtivas da Volkswagen. | Oportunidade | Média (3) | Alto (4) | Moderada (6) / Verde | Explorar | 1. Documentar arquitetura e processo de implantação para replicação futura. | Após validação inicial | Volkswagen (Doc. & QA) |
| **O5** | Desenvolvimento de Competências em Arquitetura IoT | O projeto proporciona aprendizado prático em sensores, protocolos e integração industrial. | Oportunidade | Alta (4) | Alto (4) | Alta (8) / Verde Escuro | Explorar | 1. Promover workshops internos e dividir módulos técnicos entre membros. | Sprint 3 | NaN (Dev IoT) |
| **O6** | Experiência em Gestão e Comunicação Corporativa | O trabalho colaborativo desenvolve competências gerenciais e comunicação executiva. | Oportunidade | Média-Alta (3) | Alto (4) | Alta (7) / Verde | Explorar | 1. Simular ambiente corporativo com práticas ágeis (daily, review, retrospectiva). | Sprint 3 | NaN (Scrum Master) |


&emsp; A elaboração da **Matriz de Riscos e Oportunidades** permitiu compreender de forma ampla os desafios e os potenciais ganhos relacionados à implementação da solução IoT voltada à rastreabilidade de componentes na linha de montagem.  

&emsp; No campo dos **riscos**, foram identificadas situações que podem comprometer o desempenho e a continuidade operacional do sistema. As ações propostas visam reduzir os impactos, garantindo maior estabilidade e confiabilidade ao produto final. Por outro lado, a análise de **oportunidades** revelou o potencial de fatores que reforçam o valor estratégico do projeto, posicionando-o como uma iniciativa capaz de **aumentar a eficiência**, **modernizar processos** e **gerar benefícios de longo prazo**.  

&emsp; Dessa forma, a matriz se consolida como uma ferramenta essencial para a **gestão integrada do projeto**, equilibrando riscos e oportunidades de forma clara e objetiva. O resultado é um sistema mais **seguro, escalável e alinhado às metas de inovação e sustentabilidade industrial**, fortalecendo a evolução digital e operacional da Volkswagen do Brasil.

## 5. Referências

<br><a name="ref1">[1]:</a> FERRAMENTAS DA QUALIDADE. Matriz de riscos: Matriz de probabilidade e impacto. Disponível em: https://ferramentasdaqualidade.org/matriz-de-riscos-matriz-de-probabilidade-e-impacto/. Acesso em: 24 out. 2025.

<br><a name="ref2">[2]:</a> PROJECT MANAGEMENT INSTITUTE. *A Guide to the Project Management Body of Knowledge (PMBOK® Guide)* – 7ª edição. Newtown Square, PA: PMI, 2021.  