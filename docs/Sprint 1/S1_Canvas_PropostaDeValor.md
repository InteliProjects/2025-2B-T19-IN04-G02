# S1_Canvas_PropostaDeValor.md

## Estrutura do Relatório

# Canvas Proposta de Valor
&emsp; O Canvas de Proposta de Valor[[1]](#ref1) é uma ferramenta estratégica que permite compreender profundamente o perfil do cliente e alinhar soluções às suas necessidades reais. Por meio da identificação de tarefas a serem realizadas, dores enfrentadas e ganhos esperados, esse modelo orienta a construção de produtos com maior relevância e impacto[[2]](#ref2).

&emsp; No contexto deste projeto, desenvolvido em parceria com a Volkswagen do Brasil, a aplicação do Canvas permite mapear os desafios operacionais da área de Logística, com foco no monitoramento e previsão de consumo de rodas e bancos durante a linha de montagem. 

&emsp; A solução proposta consiste em um painel de observabilidade conectado à arquitetura IoT já existente. Esse painel tem como objetivo promover eficiência, rastreabilidade e suporte à tomada de decisão com base em dados confiáveis, contribuindo para a excelência operacional da montadora.

<div align="center">
  <small><strong style="font-size: 12px;">FIGURA 1 – Canvas de Proposta de Valor (IoT Logístico)</strong></small><br>
  <img src="../../assets/sprint1/Canvas_pdv.png" alt="Canvas de Proposta de Valor - IoT Logístico" width="700"/><br>
  <small style="margin-top: 4px; font-size: 10px;">Source: Desenvolvido pelo grupo com base no modelo de Osterwalder & Pigneur</small><br>
</div>

### 1. Perfil do Cliente
O cliente principal é a área de **Operações e Logística da Volkswagen do Brasil**, responsável por garantir o fluxo contínuo e eficiente de peças na linha de montagem. 

#### 1.1. Tarefas do cliente
**Tarefas funcionais:** 
- Realizar o controle do consumo de peças apenas ao fim do dia, com base em dados manuais e não integrados.
- Estimar necessidades futuras de peças com base em experiência prévia, sem apoio de previsões automáticas.
- Buscar manualmente o equilíbrio entre o estoque mínimo e a disponibilidade imediata de componentes críticos, como rodas e bancos.
- Supervisionar o processo de montagem identificado pelos códigos 313 (rodas) e 127 (bancos), sendo que, no caso dos bancos, não há rastreamento automatizado e o controle depende de leitura manual.
  
**Tarefas sociais:**
- Manter a reputação da planta como referência em eficiência e inovação, mesmo diante de limitações tecnológicas e operacionais.
  
**Tarefas emocionais:** 
- Lidar com a pressão causada por falhas inesperadas de abastecimento, devido à ausência de dados em tempo real.
- Justificar decisões com base em informações fragmentadas, o que compromete a segurança das análises apresentadas à gestão executiva.
- Administrar o risco de paradas de linha, que podem gerar prejuízos financeiros.

#### 1.2. Dores do cliente
- Falta de **visibilidade em tempo real** sobre o consumo de peças, dificultando a identificação rápida de gargalos ou inconsistências. Isso é agravado pelo fato de que parte do controle ainda é realizado manualmente, com possibilidade de falhas na leitura dos códigos de barras.
- **Decisões operacionais reativas**, baseadas em informações fragmentadas ou desatualizadas, especialmente em casos de falha na comunicação entre sensores ou queda de energia, o que requer intervenção manual.
- **Perdas de eficiência na montagem** devido à demora na reposição de peças e ao desbalanceamento entre estoque e demanda real.
- **Risco de aumento no índice de peças rejeitadas**, impactando diretamente a produtividade e a qualidade final do produto.
- **Tempo elevado de diagnóstico** em falhas de leitura de etiquetas (PRs), que podem comprometer a rastreabilidade e a precisão no pagamento dos fornecedores, vinculado ao ponto de controle **G700**.

#### 1.3. Ganhos do cliente
- **Tomada de decisão baseada em dados**, com acesso a informações atualizadas e integradas em um único painel.
- **Melhoria da previsibilidade operacional**, permitindo antecipar demandas de consumo conforme o ritmo da linha de montagem.
- **Redução de desperdícios e do volume de estoque parado**, aumentando a eficiência logística.
- **Maior confiabilidade nos processos de qualidade**, graças à rastreabilidade e auditoria contínua dos fluxos de peças.
- **Fortalecimento da imagem institucional da Volkswagen** como referência em Indústria 4.0 e inovação digital.

### 2. Proposta de Valor

#### 2.1. Produtos e Serviços

&emsp; O produto principal é um painel digital de observabilidade, desenvolvido com base em um pipeline de dados que integra sensores e leitores à arquitetura IoT existente na planta da Volkswagen. Essa ferramenta permite o monitoramento do fluxo de peças em tempo real, com base em dados extraídos de dispositivos Keyence e SICK, por meio de uma infraestrutura cabeada via TCP/IP. A solução também contempla:

- Visualização de métricas operacionais e logísticas.  
- Alertas automáticos para anomalias e gargalos.  
- Consulta a registros estruturados.
- Funcionalidades de auditoria e rastreabilidade.q  
- Interface para tomada de decisão em nível operacional e tático.  

#### 2.2. Alívio das Dores (mapeamento: dor → funcionalidade/abordagem)
- **Falta de visibilidade sobre o consumo**: integração dos sensores em um painel unificado, acessível em tempo real.  
- **Montagem manual sem rastreamento (bancos)**: inclusão de leitura manual supervisionada e vinculação via PR.  
- **Falhas de leitura e diagnóstico lento**: registro de logs e histórico por carro e peça, com alertas automáticos.  
- **Decisões reativas e desbalanceamento de estoque**: visualização consolidada e previsões básicas de consumo.  
- **Limitações de comunicação via Wi-Fi**: uso da rede cabeada (TCP/IP) para garantir estabilidade do sistema.  

#### 2.3. Geração de Ganhos 
- **Tomada de decisão baseada em dados**: dashboard com indicadores-chave, alimentado por sensores e histórico.  
- **Redução de desperdícios**: monitoramento e ajuste do abastecimento conforme o ritmo da linha.  
- **Maior rastreabilidade e controle**: registro da peça utilizada, carro correspondente e momento exato de uso (para controle no ponto G700).  
- **Eficiência operacional**: identificação e resolução rápida de gargalos, evitando paradas e retrabalho.  
- **Fortalecimento institucional**: demonstração prática de maturidade digital e alinhamento à Indústria 4.0.  

&emsp; A proposta de valor construída responde com precisão aos desafios operacionais enfrentados pela Volkswagen do Brasil, ao conectar dados estratégicos à tomada de decisão em tempo real. A solução oferece rastreabilidade, previsibilidade e controle, promovendo ganhos mensuráveis em eficiência, redução de perdas e confiabilidade. Trata-se de uma aplicação prática com impacto direto na estabilidade da linha de montagem e na consolidação como referência em inovação industrial.

### 3. Evidências e Aderência
- Mini-tabela ligando tarefas/dores/ganhos com features e KPIs
- Nota sobre viabilidade técnica considerando leitores e stack

### 4. Referências

<br><a name="ref64">[1]:</a> OSTERWALDER, Alexander; PIGNEUR, Yves. Business Model Generation: Inovação em Modelos de Negócios: um manual para visionários, inovadores e revolucionários. Rio de Janeiro: Alta Books, 2011.

<br><a name="ref64">[2]:</a> TERA. Canvas de Proposta de Valor: o que é e como aplicar na prática. 2022. Disponível em: https://blog.somostera.com/product-management/canvas-de-proposta-de-valor. Acesso em: 21 out. 2025.
