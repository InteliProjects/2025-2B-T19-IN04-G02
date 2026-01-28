# S5 – Matriz de Riscos e Oportunidades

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

## Riscos

&emsp; A matriz tem como finalidade **identificar, classificar e mitigar riscos técnicos e operacionais** que possam comprometer o desempenho e a integridade do projeto. A figura a seguir apresenta a **disposição gráfica dos riscos**, conforme sua **probabilidade de ocorrência** e **nível de impacto**.

<div align="center">
  <sub>Imagem 1: Matriz de Risco</sub><br>
  <img src="../../assets/sprint5/Riscos.png" width="100%" 
  alt="Riscos"><br>
  <sup>Riscos</sup>
</div> <br><br>

### R1 – Integração com sistemas logísticos (Residual)
- **Ameaça:** instabilidades na integração entre API, fila de mensagens e sistemas internos.  
- **Evolução:** probabilidade reduziu progressivamente desde a Sprint 1 (90% → 70%).  
- **Probabilidade:** 70%  
- **Impacto:** 5 – Muito Alto  
- **Classificação:** Crítico  
- **Mitigação (S1–S5):** testes de carga, revisão de logs e alinhamento técnico com a TI da Volkswagen.

### R2 – Atrasos na montagem e implantação (Mitigado)
- **Ameaça:** atrasos na instalação física dos componentes IoT.  
- **Evolução:** risco mitigado a partir da Sprint 3.  
- **Probabilidade:** 30%  
- **Impacto:** 4 – Alto  
- **Classificação:** Moderado-Alto  
- **Mitigação:** monitoramento residual do cronograma.

### R3 – Falhas de comunicação Sensores/API (Residual)
- **Ameaça:** perda de pacotes ou latência elevada.  
- **Evolução:** risco estrutural mantido ao longo do projeto.  
- **Probabilidade:** 70%  
- **Impacto:** 4 – Alto  
- **Classificação:** Alto  
- **Mitigação:** monitoramento contínuo e fallback via cache local.

### R4 – Instabilidade do provedor de nuvem (Residual)
- **Ameaça:** flutuações de disponibilidade afetando o fluxo em tempo real.  
- **Probabilidade:** 50%  
- **Impacto:** 3 – Médio  
- **Classificação:** Moderado  
- **Mitigação:** monitoramento ativo e políticas de retry.

### R5 – Falhas de segurança em dados (Residual)
- **Ameaça:** vulnerabilidades de autenticação e controle de acesso.  
- **Probabilidade:** 30%  
- **Impacto:** 4 – Alto  
- **Classificação:** Moderado-Alto  
- **Mitigação:** logs de auditoria e revisão de autenticação entre módulos.

### R6 – Atraso na entrega de componentes (Mitigado)
- **Ameaça:** dependência de fornecedores.  
- **Probabilidade:** 10%  
- **Impacto:** 3 – Médio  
- **Classificação:** Baixo  
- **Mitigação:** monitoramento residual.

### R7 – Custos elevados de nuvem (Mitigado)
- **Ameaça:** custos acima do previsto.  
- **Probabilidade:** 30%  
- **Impacto:** 2 – Baixo  
- **Classificação:** Baixo  
- **Mitigação:** alertas de faturamento.

### R8 – Divergência de responsabilidades (Mitigado)
- **Ameaça:** desalinhamento de papéis no time.  
- **Probabilidade:** 20%  
- **Impacto:** 3 – Médio  
- **Classificação:** Baixo  
- **Mitigação:** uso contínuo de RACI e rituais ágeis.

### R9 – Sobrecarga e desmotivação (Mitigado)
- **Ameaça:** concentração excessiva de tarefas.  
- **Probabilidade:** 20%  
- **Impacto:** 4 – Alto  
- **Classificação:** Moderado  
- **Mitigação:** rodízio de tarefas e pair programming.

### R10 – Inconsistência na validação visual (UX) (Mitigado)
- **Ameaça:** divergência entre dados exibidos e expectativa do parceiro.  
- **Evolução:** impacto elevado na Sprint 4, mitigado na Sprint 5.  
- **Probabilidade:** 50%  
- **Impacto:** 5 – Muito Alto  
- **Classificação:** Crítico  
- **Mitigação:** ajustes visuais baseados em feedback da Volkswagen.

### R11 – Retrabalho devido ao feedback do parceiro (Residual)
- **Ameaça:** mudanças após validações finais.  
- **Probabilidade:** 40%  
- **Impacto:** 5 – Muito Alto  
- **Classificação:** Alto  
- **Mitigação:** alinhamento de critérios de aceite.

### R12 – Performance com maior volume de dados (Mitigado)
- **Ameaça:** degradação do desempenho do dashboard.  
- **Probabilidade:** 40%  
- **Impacto:** 4 – Alto  
- **Classificação:** Alto  
- **Mitigação:** paginação e otimização de queries.

### R13 – NOVO - Desalinhamento entre artefatos finais (Controlado)
- **Ameaça:** inconsistência entre dashboard, documentação e apresentação.  
- **Probabilidade:** 30%  
- **Impacto:** 5 – Muito Alto  
- **Classificação:** Alto  
- **Mitigação:** revisão cruzada dos entregáveis.

### R14 – NOVO - Interpretação incorreta do dashboard pelo avaliador (Ativo)
- **Ameaça:** leitura fora de contexto das métricas apresentadas.  
- **Probabilidade:** 40%  
- **Impacto:** 4 – Alto  
- **Classificação:** Alto  
- **Mitigação:** contextualização explícita na apresentação final.

### R15 – NOVO - Fragilidade na apresentação final (Controlado)
- **Ameaça:** falhas de narrativa ou excesso técnico.  
- **Probabilidade:** 30%  
- **Impacto:** 5 – Muito Alto  
- **Classificação:** Alto  
- **Mitigação:** roteiro estruturado e ensaios prévios.

### R16 – NOVO - Documentação final pouco acionável (Controlado)
- **Ameaça:** documentação excessivamente técnica ou pouco clara.  
- **Probabilidade:** 30%  
- **Impacto:** 4 – Alto  
- **Classificação:** Moderado-Alto  
- **Mitigação:** revisão focada em clareza e replicabilidade.

### R17 – NOVO - Resultados inconclusivos no teste de usabilidade (Residual)
- **Ameaça:** dados ambíguos ou pouco representativos.  
- **Probabilidade:** 30%  
- **Impacto:** 3 – Médio  
- **Classificação:** Moderado  
- **Mitigação:** análise crítica e explicitação de limitações.

### Tabela de Gerenciamento de Riscos – Sprint 5

| ID  | Status S5   | Título do Risco                          | Sprint Origem | P. Atual | I. Atual | Grau de Risco |
|-----|-------------|------------------------------------------|---------------|----------|----------|---------------|
| R1  | RESIDUAL    | Integração com sistemas logísticos        | S1            | 70%      | 5        | Crítico       |
| R2  | MITIGADO    | Atrasos na montagem                       | S1            | 30%      | 4        | Mod-Alto      |
| R3  | RESIDUAL    | Falhas Sensores/API                       | S1            | 70%      | 4        | Alto          |
| R4  | RESIDUAL    | Instabilidade cloud                       | S1            | 50%      | 3        | Moderado      |
| R5  | RESIDUAL    | Segurança de dados                        | S1            | 30%      | 4        | Mod-Alto      |
| R6  | MITIGADO    | Entrega de componentes                   | S1            | 10%      | 3        | Baixo         |
| R7  | MITIGADO    | Custos de nuvem                           | S1            | 30%      | 2        | Baixo         |
| R8  | MITIGADO    | Responsabilidades                        | S2            | 20%      | 3        | Baixo         |
| R9  | MITIGADO    | Sobrecarga do time                       | S2            | 20%      | 4        | Moderado      |
| R10 | MITIGADO    | Validação visual (UX)                    | S3            | 50%      | 5        | Crítico       |
| R11 | RESIDUAL    | Retrabalho por feedback                  | S4            | 40%      | 5        | Alto          |
| R12 | MITIGADO    | Performance de dados                     | S4            | 40%      | 4        | Alto          |
| R13 | CONTROLADO  | Alinhamento de artefatos                 | S5            | 30%      | 5        | Alto          |
| R14 | ATIVO       | Interpretação do avaliador               | S5            | 40%      | 4        | Alto          |
| R15 | CONTROLADO  | Apresentação final                       | S5            | 30%      | 5        | Alto          |
| R16 | CONTROLADO  | Documentação final                       | S5            | 30%      | 4        | Mod-Alto      |
| R17 | RESIDUAL    | Teste de usabilidade                     | S5            | 30%      | 3        | Moderado      |

## 2. Oportunidades

<div align="center">
  <sub>Imagem 1: Matriz de Risco</sub><br>
  <img src="../../assets/sprint5/Oportunidades.png" width="100%" 
  alt="Oportunidades"><br>
  <sup>Oportunidades</sup>
</div> <br><br>

&emsp; A matriz apresentada a seguir destaca as **principais oportunidades identificadas**, classificadas de acordo com sua **probabilidade de ocorrência** e **impacto positivo estimado**, servindo como base para o **planejamento de expansão e inovação tecnológica** do projeto.

### O1 – Melhoria da rastreabilidade logística
- **Probabilidade:** 90%  
- **Impacto:** Muito Alto  
- **Classificação:** Crítica  
- **Status final:** Parcialmente realizada

### O2 – Otimização operacional e redução de custos
- **Probabilidade:** 70%  
- **Impacto:** Alto  
- **Classificação:** Alta  
- **Status final:** Parcialmente realizada

### O3 – Melhoria na integração entre sistemas corporativos
- **Probabilidade:** 50%  
- **Impacto:** Alto  
- **Classificação:** Moderada-Alta  
- **Status final:** Parcialmente realizada

### O4 – Expansão para outras plantas do grupo
- **Probabilidade:** 40%  
- **Impacto:** Alto  
- **Classificação:** Moderada  
- **Status final:** Mantida como potencial

### O5 – Desenvolvimento de competências em Arquitetura IoT
- **Probabilidade:** 90%  
- **Impacto:** Alto  
- **Classificação:** Alta  
- **Status final:** Realizada

### O6 – Experiência em gestão e comunicação corporativa
- **Probabilidade:** 70%  
- **Impacto:** Alto  
- **Classificação:** Alta  
- **Status final:** Realizada

### O7 – Manutenção preditiva via Machine Learning
- **Probabilidade:** 30%  
- **Impacto:** Muito Alto  
- **Classificação:** Alta  
- **Status final:** Oportunidade futura

### O8 – Ajustes de dashboard com feedback da Volkswagen
- **Probabilidade:** 80%  
- **Impacto:** Muito Alto  
- **Classificação:** Crítica  
- **Status final:** Realizada

### O9 – Documentação para implantação corporativa
- **Probabilidade:** 50%  
- **Impacto:** Alto  
- **Classificação:** Moderada-Alta  
- **Status final:** Parcialmente realizada

### O10 – NOVO - Consolidação do projeto como case completo
- **Probabilidade:** 90%  
- **Impacto:** Muito Alto  
- **Classificação:** Crítica  
- **Status final:** Realizada

### Tabela de Gerenciamento de Oportunidades – Sprint 5

| ID  | Status S5  | Título da Oportunidade            | Sprint Origem |
|-----|------------|-----------------------------------|---------------|
| O1  | PARCIAL    | Rastreabilidade logística         | S1            |
| O2  | PARCIAL    | Otimização operacional            | S1            |
| O3  | PARCIAL    | Integração de sistemas            | S1            |
| O4  | POTENCIAL  | Expansão para outras plantas      | S1            |
| O5  | REALIZADA  | Competências em IoT               | S1            |
| O6  | REALIZADA  | Gestão e comunicação              | S1            |
| O7  | FUTURA     | Manutenção preditiva              | S3            |
| O8  | REALIZADA  | Ajustes de dashboard              | S4            |
| O9  | PARCIAL    | Documentação corporativa          | S4            |
| O10 | REALIZADA  | Case completo                     | S5            |

## 3. Conclusão

&emsp; A Matriz de Riscos e Oportunidades da Sprint 5 evidencia a evolução consistente do projeto ao longo de todas as sprints, com redução progressiva dos riscos técnicos e fortalecimento das capacidades operacionais, gerenciais e comunicacionais.

&emsp; Os riscos remanescentes concentram-se majoritariamente em aspectos de interpretação, validação e comunicação, enquanto as oportunidades demonstram a consolidação da solução como um case IoT completo, replicável e alinhado ao contexto industrial real.

## 4. Referências

<a name="ref1">[1]</a> FERRAMENTAS DA QUALIDADE. *Matriz de riscos: Matriz de probabilidade e impacto*. Disponível em: https://ferramentasdaqualidade.org/matriz-de-riscos-matriz-de-probabilidade-e-impacto/. Acesso em: 24 out. 2025.

<a name="ref2">[2]</a> PROJECT MANAGEMENT INSTITUTE. *A Guide to the Project Management Body of Knowledge (PMBOK® Guide)* – 7ª edição. Newtown Square, PA: PMI, 2021.
