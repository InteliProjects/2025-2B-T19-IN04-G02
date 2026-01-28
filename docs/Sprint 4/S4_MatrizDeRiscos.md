# S4 – Matriz de Riscos e Oportunidades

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
  <img src="../../assets/sprint4/Riscos.png" width="100%" 
  alt="Riscos"><br>
  <sup>Riscos</sup>
</div> <br><br>

### R1 – Integração com sistemas logísticos (Ativo)
**Ameaça:** instabilidades na integração entre API, fila e sistemas internos.  
**Evolução:** probabilidade reduziu (90% → 70%).  
**Probabilidade:** 70%  
**Impacto:** 5 – Muito Alto  
**Classificação:** Crítico  
**Mitigação (S4):** ampliar testes em horários de pico e revisar logs com a TI da Volkswagen.

### R2 – Atrasos na montagem e implantação (Mitigado)
**Ameaça:** eventuais atrasos na instalação física dos componentes.
**Evolução:** risco mantido como mitigado desde a Sprint 3.
**Probabilidade:** 30%
**Impacto:** 4 – Alto
**Classificação:** Moderado-Alto
**Mitigação (S4):** apenas monitoramento residual; atividade não apresenta risco ativo.

### R3 – Falhas de comunicação Sensores/API (Ativo)
**Ameaça:** perda de pacotes ou alta latência.  
**Evolução:** risco mantido.  
**Probabilidade:** 70%  
**Impacto:** 4 – Alto  
**Classificação:** Alto  
**Mitigação (S4):** monitorar perda de pacotes e validar fallback via cache local ampliado.

### R4 – Instabilidade do provedor de nuvem (Ativo)
**Ameaça:** flutuações de disponibilidade podem afetar o fluxo em tempo real.  
**Probabilidade:** 50%  
**Impacto:** 3 – Médio  
**Classificação:** Moderado  
**Mitigação (S4):** monitoramento ativo e revisão de políticas de escalabilidade.

### R5 – Falhas de segurança em dados (Ativo)
**Ameaça:** vulnerabilidades e fragilidades de autenticação.  
**Probabilidade:** 30%  
**Impacto:** 4 – Alto  
**Classificação:** Moderado-Alto  
**Mitigação (S4):** reforçar logs de auditoria e revisar autenticação entre módulos.

### R6 – Atraso na entrega de componentes (Mitigado)
**Ameaça:** problemas com fornecedores afetariam o cronograma de montagem.  
**Probabilidade:** reduzida para 10%  
**Impacto:** Médio  
**Classificação:** Baixo  
**Evolução:** risco praticamente eliminado.  
**Mitigação (S3):** monitorar apenas para garantia de reposição futura.

### R7 – Custos elevados de nuvem (Mitigado)
**Ameaça:** custos acima do esperado podem afetar orçamento do projeto.  
**Probabilidade:** 30%  
**Impacto:** Baixo  
**Classificação:** Baixo  
**Mitigação (S3):** manter alertas de faturamento e ajustar políticas de uso conforme a demanda.

### R8 – Divergência de responsabilidades (Em queda)
**Ameaça:** desalinhamento entre papéis.  
**Evolução:** probabilidade caiu (30% → 20%).  
**Probabilidade:** 20%  
**Impacto:** 3 – Médio  
**Classificação:** Baixo  
**Mitigação (S4):** manter quadro RACI atualizado e rituais ágeis constantes.

### R9 – Sobrecarga e desmotivação (Em queda)
**Ameaça:** acúmulo de tarefas em poucos membros.  
**Evolução:** probabilidade caiu (30% → 20%).  
**Probabilidade:** 20%  
**Impacto:** 4 – Alto  
**Classificação:** Moderado  
**Mitigação (S4):** rodízio de tarefas e uso contínuo de pair programming.

### R10 – Inconsistência na validação visual (UX) (Ativo)
**Ameaça:** divergência entre dados exibidos e expectativa do parceiro.  
**Evolução:** impacto aumentou (4 → 5).  
**Probabilidade:** 50%  
**Impacto:** 5 – Muito Alto  
**Classificação:** Crítico  
**Mitigação (S4):** ajustes visuais com base no feedback da Volkswagen.

### R11 – Retrabalho devido ao feedback do parceiro (Novo)
**Ameaça:** mudanças adicionais após validações podem gerar atraso ou retrabalho.  
**Probabilidade:** 50%  
**Impacto:** 5 – Muito Alto  
**Classificação:** Alto  
**Mitigação (S4):** priorizar correções críticas e alinhar critérios de aceite.

### R12 – Performance com maior volume de dados (Novo)
**Ameaça:** queda de performance do dashboard com maior densidade de registros.  
**Probabilidade:** 50%  
**Impacto:** 4 – Alto  
**Classificação:** Alto  
**Mitigação (S4):** aplicar paginação, otimizar queries e avaliar pré-aggregação.

### Tabela de Gerenciamento de Riscos – Sprint 4

| ID  | Status S4   | Título do Risco                                   | Evolução (S3 ➔ S4)        | P. Atual | I. Atual | Grau de Risco    | Plano de Ação (Sprint 4)                                      | Data Identif. |
|:---:|:------------|----------------------------------------------------|:---------------------------|:-------:|:-------:|:-----------------:|----------------------------------------------------------------|:-------------:|
| R1  | *ATIVO*     | Integração com Sistemas Logísticos                 | P5 ➔ P4 (Probabilidade ↓) | *70%*   | *5*     | *Crítico (9)*     | Testes de carga em horários de pico e revisão dos logs com TI da VW. | Sprint 1     |
| R2 | *MITIGADO* | Atrasos na Montagem e Implantação | (P4/I4 ➔ P2/I4) | *30%* | *4* | *Mod-Alto (6)* | Monitorar cronograma; fase crítica de montagem superada. Restam ajustes finos. | Sprint 1 |
| R3  | *ATIVO*     | Falhas na Comunicação (Sensores/API)               | ↔ Mantido (P4/I4)         | *70%*   | *4*     | *Alto (8)*        | Monitorar perda de pacotes, validar fallback com cache ampliado.      | Sprint 1     |
| R4  | *ATIVO*     | Instabilidade no Provedor Cloud                    | ↔ Mantido (P3/I3)         | *50%*   | *3*     | *Moderado (6)*    | Revisar políticas de retry e monitorar alertas automáticos.           | Sprint 1     |
| R5  | *ATIVO*     | Falhas na Segurança de Dados                       | ↔ Mantido (P2/I4)         | *30%*   | *4*     | *Mod-Alto (6)*    | Reforçar logs de auditoria e revisar autenticação entre módulos.      | Sprint 1     |
| R6 | *MITIGADO* | Atraso na Entrega de Componentes | (P3/I3 ➔ P1/I3) | *10%* | *3* | *Baixo (4)* | Risco controlado. Componentes principais recebidos e em uso. | Sprint 1 |
| R7 | *MITIGADO*  | Custos Elevados de Nuvem | ↔ Mantido (P2/I2) | *30%* | *2* | *Baixo (4)* | Manter alertas de faturamento configurados na AWS/Azure. | Sprint 1 |
| R8  | *EM QUEDA*  | Divergência de Responsabilidades                   | P3 ➔ P2 (Probabilidade ↓) | *20%*   | *3*     | *Baixo (3)*       | Manter quadro RACI atualizado e alinhamentos recorrentes.             | Sprint 2     |
| R9  | *EM QUEDA*  | Sobrecarga e Desmotivação                          | P3 ➔ P2 (Probabilidade ↓) | *20%*   | *4*     | *Moderado (5)*    | Rodízio de tarefas e fortalecimento do pair programming.              | Sprint 2     |
| R10 | *ATIVO*     | Inconsistência na Validação Visual (UX)            | I4 ➔ I5 (Impacto ↑)       | *50%*   | *5*     | *Crítico (10)*    | Ajustar dashboard conforme feedback visual e validar com usuários-chave. | Sprint 3     |
| R11 | *NOVO*      | Retrabalho devido ao Feedback do Parceiro          | *Novo Risco*              | *50%*   | *5*     | *Alto (7)*        | Priorizar correções críticas e alinhar critérios de aceite final.     | Sprint 4     |
| R12 | *NOVO*      | Performance com Maior Volume de Dados              | *Novo Risco*              | *50%*   | *4*     | *Alto (7)*        | Aplicar paginação, otimizar consultas e avaliar pré-agragação.        | Sprint 4     |

## 2. Oportunidades

&emsp; A matriz apresentada a seguir destaca as **principais oportunidades identificadas**, classificadas de acordo com sua **probabilidade de ocorrência** e **impacto positivo estimado**, servindo como base para o **planejamento de expansão e inovação tecnológica** do projeto.

<div align="center">
  <sub>Imagem 1: Matriz de Risco</sub><br>
  <img src="../../assets/sprint4/Oportunidades.png" width="100%" 
  alt="Oportunidades"><br>
  <sup>Oportunidades</sup>
</div> <br><br>

### **O1 – Melhoria da rastreabilidade logística**
- **Oportunidade:** ampliar o controle e acompanhamento das operações logísticas, garantindo maior precisão no rastreamento de materiais e eventos.  
- **Probabilidade:** 90%  
- **Impacto:** Muito Alto  
- **Classificação:** Crítica  
- **Ação:** expandir o uso de sensores inteligentes e integrar o sistema a mais pontos da cadeia logística para obter dados em tempo real.

### **O2 – Otimização operacional e redução de custos**
- **Oportunidade:** reduzir desperdícios e retrabalhos por meio da automação e do monitoramento contínuo do processo.  
- **Probabilidade:** 70%  
- **Impacto:** Alto  
- **Classificação:** Alta  
- **Ação:** usar métricas coletadas para identificar gargalos e orientar melhorias contínuas.

### **O3 – Melhoria na integração entre sistemas corporativos**
- **Oportunidade:** garantir comunicação mais eficiente e segura entre plataformas internas.  
- **Probabilidade:** 50%  
- **Impacto:** Alto  
- **Classificação:** Moderada-Alta  
- **Ação:** padronizar formatos de dados e implementar rotinas de sincronização.

### **O4 – Expansão para outras plantas do grupo**
- **Oportunidade:** replicar o sistema para outras unidades industriais, ampliando o retorno do investimento.  
- **Probabilidade:** 40%  
- **Impacto:** Alto  
- **Classificação:** Moderada  
- **Ação:** documentar processos de implantação e manter arquitetura modular e replicável.

### **O5 – Desenvolvimento de competências em Arquitetura IoT**
- **Oportunidade:** ampliar conhecimento prático em sensores, gateways, protocolos e integração industrial.  
- **Probabilidade:** 90%  
- **Impacto:** Alto  
- **Classificação:** Alta  
- **Ação:** promover treinamentos internos e distribuir responsabilidades técnicas de forma equilibrada.

### **O6 – Experiência em gestão e comunicação corporativa**
- **Oportunidade:** consolidar práticas de trabalho colaborativo, comunicação profissional e organização ágil.  
- **Probabilidade:** 70%  
- **Impacto:** Alto  
- **Classificação:** Alta  
- **Ação:** reforçar rituais ágeis, desenvolver apresentações executivas e produzir documentação técnica clara.

### **O7 – Manutenção preditiva via Machine Learning**
- **Probabilidade:** 30%  
- **Impacto:** Muito Alto  
- **Classificação:** Alta  
- **Ação:** iniciar coleta e estruturação de dados históricos para futuros modelos preditivos.

### **O8 – Ajustes de dashboard com feedback da Volkswagen (Nova)**
- **Oportunidade:** aprimorar a interface e a usabilidade do dashboard com base na percepção real do usuário final.  
- **Probabilidade:** 80%  
- **Impacto:** Muito Alto  
- **Classificação:** Crítica  
- **Ação:** aplicar melhorias visuais e funcionais sugeridas pelo parceiro e padronizar a experiência de uso.

### **O9 – Documentação para implantação corporativa (Nova)**
- **Oportunidade:** criar um processo formal de implantação que permita replicar o sistema em outras plantas da Volkswagen.  
- **Probabilidade:** 50%  
- **Impacto:** Alto  
- **Classificação:** Moderada-Alta  
- **Ação:** elaborar documentação modular, clara e pronta para replicação corporativa.

&emsp; As oportunidades identificadas na Sprint 4 foram revisitadas para avaliar sua evolução, relevância atual e potencial de impacto no projeto. Observa-se que várias delas já estão em fase de consolidação prática, enquanto novas oportunidades — como *O8* e *O9* — emergiram diretamente dos testes finais, do feedback da Volkswagen e da preparação para a implantação corporativa. A análise refinada permite compreender quais oportunidades estão sendo efetivamente aproveitadas e quais configuram caminhos estratégicos para expansão futura da solução.

### Tabela de Gerenciamento de Oportunidades – Sprint 4

| ID | Status S4                | Título da Oportunidade                       | Evolução (S3 ➔ S4)                  | Prob. | Imp. | Classificação     | Ação de Aproveitamento (Sprint 4)                            | Data Identif. |
|:--:|:--------------------------|-----------------------------------------------|:------------------------------------|:-----:|:---:|:------------------:|----------------------------------------------------------------|:-------------:|
| O1 | *PARCIALMENTE REALIZADA* | Melhoria da Rastreabilidade Logística         | ↔ Mantida (P4/I5)                   | *90%* | *5* | *Crítica*          | Demonstrar estabilidade do fluxo de rastreamento.             | Sprint 1      |
| O2 | *PARCIALMENTE REALIZADA* | Otimização Operacional e Redução de Custos    | ↔ Mantida (P3/I4)                   | *70%* | *4* | *Alta*             | Coletar métricas de tempo e identificar gargalos.             | Sprint 1      |
| O3 | *PARCIALMENTE REALIZADA* | Melhoria na Integração entre Sistemas         | ↔ Mantida (P3/I4)                   | *50%* | *4* | *Mod-Alta*         | Documentar fluxos e padronizar formatos de dados.            | Sprint 1      |
| O4 | *MANTIDA*                | Expansão para Outras Plantas do Grupo         | ↔ Mantida (P2/I4)                   | *40%* | *4* | *Moderada*         | Criar manual de implantação e manter arquitetura modular.     | Sprint 1      |
| O5 | *REALIZADA*              | Desenvolvimento de Competências em Arquitetura IoT | Evoluiu para realizada          | *90%* | *4* | *Alta*             | Registrar lições aprendidas e consolidar práticas técnicas.   | Sprint 1      |
| O6 | *MANTIDA*                | Experiência em Gestão e Comunicação Corporativa | ↔ Mantida (P3/I4)                 | *70%* | *4* | *Alta*             | Organizar apresentação executiva final e relatórios técnicos. | Sprint 1      |
| O7 | *MANTIDA*                | Manutenção Preditiva via Machine Learning      | ↔ Mantida (P3/I5)                   | *30%* | *5* | *Alta*             | Continuar coleta de dados históricos para modelos futuros.    | Sprint 3      |
| O8 | *NOVA*                   | Ajustes de Dashboard com Feedback da Volkswagen | *Nova Oportunidade*                | *80%* | *5* | *Crítica*          | Refinar UX e aplicar ajustes visuais conforme feedback.       | Sprint 4      |
| O9 | *NOVA*                   | Documentação para Implantação Corporativa      | *Nova Oportunidade*                | *50%* | *4* | *Mod-Alta*         | Padronizar documentação e criar guia replicável.             | Sprint 4      |


## 3. Quadro RACI – Sprint 4

&emsp; O Quadro RACI foi atualizado para refletir as atividades críticas da Sprint 4, direcionadas à finalização dos artefatos do ciclo: *Dashboard*, *Análise Financeira* e *Arquitetura – Parte 2*. A distribuição de responsabilidades mantém a solidez já observada nas sprints anteriores, mas incorpora ajustes necessários para acomodar o trabalho de refinamento visual, validações finais e alinhamento técnico com a Volkswagen.


| Entregável / Atividade | R | A | C | I |
|---|---|---|---|---|
| Ajustes visuais no dashboard | Leon | Aira | Rapha | Time |
| Performance e otimização | Katz | Leon | Alice | Time |
| Testes finais de integração | Rapha | Alice | Katz | Time |
| Segurança e autenticação | Katz | Aira | Leon | Time |
| Documentação de implantação | Rui | Aira | Alice | Time |
| Monitoramento de riscos | Scrum Master | Prof. | Time | VW |

## 4. Conclusão

&emsp; A revisão da Matriz de Riscos para a Sprint 4 evidencia a transição do projeto para uma fase de maior maturidade operacional e foco no usuário final. Os riscos técnicos que dominavam as primeiras sprints encontram-se controlados, enquanto novas ameaças emergiram a partir do uso real do sistema — especialmente aquelas relacionadas à experiência visual (R10) e ao feedback direto da Volkswagen (R11).

&emsp; O avanço das entregas permitiu reduzir a probabilidade de riscos estruturais, como integração e responsabilidades internas, ao mesmo tempo em que destacou a importância da performance e da consistência visual na etapa final de validação. O projeto mantém um nível de risco estável e administrável, com planos de mitigação ativos que asseguram o cumprimento dos objetivos da Sprint 4 e preparam o terreno para a consolidação da solução.


## 5. Referências

<br><a name="ref1">[1]:</a> FERRAMENTAS DA QUALIDADE. Matriz de riscos: Matriz de probabilidade e impacto. Disponível em: https://ferramentasdaqualidade.org/matriz-de-riscos-matriz-de-probabilidade-e-impacto/. Acesso em: 24 out. 2025.

<br><a name="ref2">[2]:</a> PROJECT MANAGEMENT INSTITUTE. A Guide to the Project Management Body of Knowledge (PMBOK® Guide) – 7ª edição. Newtown Square, PA: PMI, 2021.