# S3 – Matriz de Riscos e Oportunidades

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
  <img src="../../assets/sprint3/Riscos.png" width="100%" 
  alt="Riscos"><br>
  <sup>Riscos</sup>
</div> <br><br>

### R1 – Integração com sistemas logísticos existentes (Ativo)
**Ameaça:** dificuldades persistentes na integração entre a solução IoT e os sistemas logísticos internos podem gerar falhas na troca de informações.  
**Probabilidade:** 90%  
**Impacto:** Muito Alto  
**Classificação:** Crítico  
**Evolução:** mantido no mesmo nível da Sprint 2.  
**Mitigação (S3):** intensificar testes de carga na API, validar logs em tempo real com o time de TI da Volkswagen e revisar rotinas de integração em horários de pico.

### R2 – Atrasos na montagem e implantação (Mitigado)
**Ameaça:** atrasos durante a instalação física dos sensores e modem IoT poderiam afetar o cronograma inicial.  
**Probabilidade:** reduziu de 70% para 30%  
**Impacto:** Alto  
**Classificação:** Moderado-Alto  
**Evolução:** queda significativa devido ao avanço da montagem técnica.  
**Mitigação (S3):** monitorar cronograma apenas para ajustes finais; risco encontra-se sob controle.

### R3 – Falhas na comunicação entre sensores e API (Ativo)
**Ameaça:** intermitências na conexão podem gerar perda de pacotes ou duplicação de eventos.  
**Probabilidade:** 70%  
**Impacto:** Alto  
**Classificação:** Alto  
**Evolução:** risco mantido.  
**Mitigação (S3):** seguir com testes de heartbeat, validação do buffer local e análise de latência na rede interna.

### R4 – Instabilidade no provedor de nuvem (Ativo)
**Ameaça:** falhas de disponibilidade ou lentidão podem comprometer o pipeline em tempo real.  
**Probabilidade:** 50%  
**Impacto:** Médio  
**Classificação:** Moderado  
**Evolução:** risco estável.  
**Mitigação (S3):** validar rotinas de reconexão automática e revisar políticas de retry em APIs.

### R5 – Falhas de segurança em dados (Ativo)
**Ameaça:** vulnerabilidades podem permitir acesso indevido ou exposição de dados sensíveis.  
**Probabilidade:** 30%  
**Impacto:** Alto  
**Classificação:** Moderado-Alto  
**Evolução:** mantido.  
**Mitigação (S3):** realizar code review focado em SQL Injection e reforçar autenticação entre módulos.

### R6 – Atraso na entrega de componentes (Mitigado)
**Ameaça:** problemas com fornecedores afetariam o cronograma de montagem.  
**Probabilidade:** reduzida para 10%  
**Impacto:** Médio  
**Classificação:** Baixo  
**Evolução:** risco praticamente eliminado.  
**Mitigação (S3):** monitorar apenas para garantia de reposição futura.

### R7 – Custos elevados de nuvem (Ativo)
**Ameaça:** custos acima do esperado podem afetar orçamento do projeto.  
**Probabilidade:** 30%  
**Impacto:** Baixo  
**Classificação:** Baixo  
**Mitigação (S3):** manter alertas de faturamento e ajustar políticas de uso conforme a demanda.

### R8 – Divergência de responsabilidades (Em queda)
**Ameaça:** desalinhamento entre papéis pode gerar retrabalho ou inconsistências nas entregas.  
**Probabilidade:** caiu de 50% para 30%  
**Impacto:** Médio  
**Classificação:** Baixo  
**Mitigação (S3):** manter quadro RACI ativo e rituais ágeis recorrentes.

### R9 – Sobrecarga de tarefas e desmotivação (Em queda)
**Ameaça:** acúmulo de responsabilidades em poucos membros pode comprometer ritmo e qualidade.  
**Probabilidade:** reduziu de 50% para 30%  
**Impacto:** Alto  
**Classificação:** Moderado-Alto  
**Mitigação (S3):** redistribuição concluída; foco atual em pair programming.

### R10 – Inconsistência na validação de dados (UX) (Novo)
**Ameaça:** discrepâncias entre interface, dados exibidos e expectativas do usuário durante testes visuais e funcionais.  
**Probabilidade:** 50%  
**Impacto:** Alto  
**Classificação:** Alto  
**Mitigação (S3):** realizar UAT com usuários-chave, ajustar dashboards e validar fluxos visuais antes da entrega final.


&emsp; A tabela abaixo apresenta o status consolidado dos riscos. A coluna *"Evolução (S2 ➔ S3)"* demonstra a variação da probabilidade (P) e impacto (I) em comparação à Sprint 2, evidenciando a eficácia das ações de mitigação.


### Tabela de Gerenciamento de Riscos

| ID | Status S3 | Título do Risco | Evolução (S2 ➔ S3) | P. Atual | I. Atual | Grau de Risco | Plano de Ação (Sprint 3) | Data Identif. |
|:---:|:---:|:---|:---:|:---:|:---:|:---:|:---|:---:|
| R1 | *ATIVO* | Integração com Sistemas Logísticos | ↔ Mantido (P5/I5) | *90%* | *5* | *Crítico (10)* | Intensificar testes de carga na API e validar logs em tempo real junto à TI da VW. | Sprint 1 |
| R2 | *MITIGADO* | Atrasos na Montagem e Implantação | (P4/I4 ➔ P2/I4) | *30%* | *4* | *Mod-Alto (6)* | Monitorar cronograma; fase crítica de montagem superada. Restam ajustes finos. | Sprint 1 |
| R3 | *ATIVO* | Falhas na Comunicação (Sensores/API) | ↔ Mantido (P4/I4) | *70%* | *4* | *Alto (8)* | Manter testes de heartbeat dos sensores e buffer local ativado. | Sprint 1 |
| R4 | *ATIVO* | Instabilidade no Provedor Cloud | ↔ Mantido (P3/I3) | *50%* | *3* | *Moderado (6)* | Validar rotinas de reconexão automática implementadas no código. | Sprint 1 |
| R5 | *ATIVO* | Falhas na Segurança de Dados | ↔ Mantido (P2/I4) | *10%* | *4* | *Mod-Alto (6)* | Realizar code review focado em SQL Injection antes da entrega final. | Sprint 1 |
| R6 | *MITIGADO* | Atraso na Entrega de Componentes | (P3/I3 ➔ P1/I3) | *10%* | *3* | *Baixo (4)* | Risco controlado. Componentes principais recebidos e em uso. | Sprint 1 |
| R7 | *ATIVO* | Custos Elevados de Nuvem | ↔ Mantido (P2/I2) | *30%* | *2* | *Baixo (4)* | Manter alertas de faturamento configurados na AWS/Azure. | Sprint 1 |
| R8 | *EM QUEDA* | Divergência de Responsabilidades | (P3/I3 ➔ P2/I3) | *30%* | *3* | *Baixo (5)* | RACI efetivo. Manter rituais ágeis para garantir alinhamento contínuo. | Sprint 2 |
| R9 | *EM QUEDA* | Sobrecarga e Desmotivação | (P3/I4 ➔ P2/I4) | *30%* | *4* | *Mod-Alto (6)* | Redistribuição realizada. Focar em pair programming nesta reta final. | Sprint 2 |
| R10 | *NOVO* | *Inconsistência na Validação de Dados (UX)* | *Novo Risco* | *50%* | *4* | *Alto (7)* | Realizar testes de aceitação (UAT) com usuários e ajustar dashboards conforme feedback visual. | *Sprint 3* |

---

## 2. Oportunidades

&emsp; A matriz apresentada a seguir destaca as **principais oportunidades identificadas**, classificadas de acordo com sua **probabilidade de ocorrência** e **impacto positivo estimado**, servindo como base para o **planejamento de expansão e inovação tecnológica** do projeto.

<div align="center">
  <sub>Imagem 1: Matriz de Risco</sub><br>
  <img src="../../assets/sprint3/Oportunidades.png" width="100%" 
  alt="Oportunidades"><br>
  <sup>Oportunidades</sup>
</div> <br><br>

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

### **O7 – Manutenção preditiva via Machine Learning (Nova)**
**Probabilidade:** 30%  
**Impacto:** Muito Alto  
**Classificação:** Alta  
**Ação (S3):** iniciar coleta e preparação de dataset histórico para modelos futuros.

&emsp; As oportunidades foram reavaliadas para identificar quais já estão sendo capitalizadas. Nota-se que a oportunidade *O5* evoluiu para uma realidade em andamento e uma nova oportunidade *O7* foi mapeada visando o futuro do projeto.

| ID | Título | Evolução (S2 ➔ S3) | Prob. | Imp. | Ação de Aproveitamento (Sprint 3) | Data Identif. |
|:--:|:---|:---:|:---:|:---:|:---|:---:|
| O1 | Melhoria da Rastreabilidade Logística | ↔ (P4/I5) | *90%* | *5* | Apresentar protótipo funcional com dados reais para stakeholders. | Sprint 1 |
| O2 | Otimização Operacional | ↔ (P3/I4) | *70%* | *4* | Coletar métricas de tempo de processo durante os testes piloto. | Sprint 1 |
| O3 | Integração entre Sistemas | ↔ (P3/I4) | *50%* | *4* | Documentar Swagger da API para facilitar adoção pela TI da VW. | Sprint 1 |
| O4 | Expansão para outras plantas | ↔ (P2/I4) | *30%* | *4* | Criar manual de deployment replicável. | Sprint 1 |
| O5 | Competências em Arquitetura IoT | (Realizado) | *90%* | *4* | Time já domina a tecnologia; documentar lições aprendidas. | Sprint 1 |
| O6 | Experiência em Gestão Corporativa | ↔ (P3/I4) | *70%* | *4* | Realizar apresentação executiva formal. | Sprint 1 |
| O7 | *Manutenção Preditiva via ML* | *Nova Oport.* | *30%* | *5* | Iniciar coleta de dataset histórico para treinar modelos futuros. | *Sprint 3* |

---

## 3. Quadro RACI

&emsp; O Quadro RACI foi atualizado para refletir as atividades críticas da Sprint 3, que focam em *Testes, Validação e Documentação Final*. A estrutura de responsabilidades permanece sólida, conforme feedback positivo da Sprint 2, mas com ajustes nas tarefas.

| Entregável / Atividade Sprint 3 | Responsável (R) | Aprovador (A) | Consultado (C) | Informado (I) |
|----------------------------------|-----------------|----------------|----------------|----------------|
| Execução de Testes de Integração (API) | Rapha | Alice | Katz | Time |
| Testes de Aceitação do Usuário (UAT) | Alice | Prof. Orientador | Leon | Time |
| Ajustes de Interface (Front-end/Dash) | Leon | Aira | Rapha | Time |
| Correção de Bugs (Refatoração) | Katz | Leon | Rui | Time |
| Documentação Final e Manual | Rui | Aira | Alice | Time |
| Monitoramento de Riscos S3 | Scrum Master | Prof. Orientador | Time | Stakeholders |

---

## 4. Conclusão e Síntese

A revisão da Matriz de Riscos para a Sprint 3 demonstra um amadurecimento no controle do projeto. A introdução da rastreabilidade histórica permitiu visualizar que os riscos operacionais (R2, R6), que eram críticos no início, foram mitigados com sucesso através da entrega de materiais e avanço da montagem.

O projeto segue com nível de risco controlado, onde a maioria dos itens críticos (como R1) está sendo monitorada ativamente com planos de contingência testados, garantindo a aderência aos prazos de entrega da Sprint 3.

## 5. Referências

<br><a name="ref1">[1]:</a> FERRAMENTAS DA QUALIDADE. Matriz de riscos: Matriz de probabilidade e impacto. Disponível em: https://ferramentasdaqualidade.org/matriz-de-riscos-matriz-de-probabilidade-e-impacto/. Acesso em: 24 out. 2025.

<br><a name="ref2">[2]:</a> PROJECT MANAGEMENT INSTITUTE. A Guide to the Project Management Body of Knowledge (PMBOK® Guide) – 7ª edição. Newtown Square, PA: PMI, 2021.