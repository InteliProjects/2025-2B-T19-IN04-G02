# S1 – Matriz de Riscos e Oportunidades

## Contexto Geral

&emsp; A **Matriz de Riscos**, ou **Matriz de Probabilidade e Impacto**, é uma ferramenta de **gestão de riscos** que permite identificar, avaliar e priorizar eventos com base em duas dimensões: **probabilidade de ocorrência** e **impacto sobre os objetivos do projeto**.  

&emsp; Conforme descrito por *Ferramentas da Qualidade*[[1]](#ref1), essa matriz facilita a **visualização dos riscos de forma clara e precisa**, auxiliando na **tomada de decisão** e na **definição de medidas preventivas**. Sua natureza gráfica permite identificar rapidamente quais riscos exigem maior atenção e quais possuem impacto reduzido.  

&emsp; A matriz de riscos e oportunidades foi elaborada considerando a implementação da solução IoT para o monitoramento e rastreabilidade do consumo de componentes (rodas e bancos) na linha de montagem da Volkswagen do Brasil. O objetivo é identificar, avaliar e mitigar os principais *riscos técnicos, operacionais e estratégicos, bem como destacar **oportunidades de valor* associadas à digitalização e automação dos processos.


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
  <img src="../../assets/sprint1/Riscos.png" width="100%" 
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

&emsp; A análise de riscos permitiu identificar os principais pontos que podem afetar o andamento e o funcionamento do sistema. Os riscos mais relevantes estão ligados à **integração com sistemas já existentes**, à **comunicação entre sensores** e à **implantação da infraestrutura**, que exigem maior atenção durante a execução.  

&emsp; As medidas propostas buscam **prevenir falhas técnicas e evitar atrasos**, garantindo que o produto final opere de forma estável e segura. Com o acompanhamento contínuo e o planejamento adequado, é possível **reduzir significativamente os impactos** e manter o **projeto dentro do prazo e da qualidade esperada**.

## 2. Oportunidades

&emsp; A matriz apresentada a seguir destaca as **principais oportunidades identificadas**, classificadas de acordo com sua **probabilidade de ocorrência** e **impacto positivo estimado**, servindo como base para o **planejamento de expansão e inovação tecnológica** do projeto.

<div align="center">
  <sub>Imagem 1: Matriz de Risco</sub><br>
  <img src="../../assets/sprint1/Oportunidades.png" width="100%" 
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

&emsp; A análise de oportunidades mostra o **potencial de crescimento e inovação** que o projeto pode gerar além da sua aplicação inicial. Essas oportunidades fortalecem o impacto positivo do projeto, evidenciando que, além de atender às necessidades atuais, o sistema possui **capacidade de evolução contínua**, acompanhando as transformações tecnológicas e as demandas do mercado.

## 3. Conclusão

&emsp; A elaboração da **Matriz de Riscos e Oportunidades** permitiu compreender de forma ampla os desafios e os potenciais ganhos relacionados à implementação da solução IoT voltada à rastreabilidade de componentes na linha de montagem.  

&emsp; No campo dos **riscos**, foram identificadas situações que podem comprometer o desempenho e a continuidade operacional do sistema. As ações propostas visam reduzir os impactos, garantindo maior estabilidade e confiabilidade ao produto final. Por outro lado, a análise de **oportunidades** revelou o potencial de fatores que reforçam o valor estratégico do projeto, posicionando-o como uma iniciativa capaz de **aumentar a eficiência**, **modernizar processos** e **gerar benefícios de longo prazo**.  

&emsp; Dessa forma, a matriz se consolida como uma ferramenta essencial para a **gestão integrada do projeto**, equilibrando riscos e oportunidades de forma clara e objetiva. O resultado é um sistema mais **seguro, escalável e alinhado às metas de inovação e sustentabilidade industrial**, fortalecendo a evolução digital e operacional da Volkswagen do Brasil.

## 4. Referências

<br><a name="re1f1">[1]:</a> FERRAMENTAS DA QUALIDADE. Matriz de riscos: Matriz de probabilidade e impacto. Disponível em: https://ferramentasdaqualidade.org/matriz-de-riscos-matriz-de-probabilidade-e-impacto/. Acesso em: 24 out. 2025.