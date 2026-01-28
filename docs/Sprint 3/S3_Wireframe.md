# Wireframes e Fluxo da Solução

## Visão Geral

Um wireframe é a representação estrutural de uma interface digital, funcionando como um esqueleto que organiza os elementos principais de forma simples e objetiva. Ele é utilizado para planejar como o usuário vai navegar e interagir com o produto, sem distrações visuais como cores, imagens ou tipografias finais. Seu papel é facilitar a compreensão do fluxo, definir a hierarquia das informações e validar ideias antes de avançar para etapas mais detalhadas do design, como mockups e protótipos. Além disso, é uma ferramenta essencial para alinhar expectativas entre os desenvolvedores do produto e stakeholders, garantindo que todos compreendam a estrutura da solução antes da implementação visual e técnica. No nosso caso, ele demonstra como a solução atende as dores mapeadas na jornada de usuário construída pela nossa equipe e como cumpre as User Stories priorizadas.

A interface foi desenhada para centralizar informações, permitindo que Renato antecipe problemas de ruptura de estoque e evite paradas na linha de montagem.

## 1. Acesso Seguro (Login)

**Contexto:** Garante que apenas pessoas autorizadas tenham acesso a dados da produção e estoque.

### Estrutura e Justificativa
| Elemento | Conexão com User Stories / Jornada | Justificativa |
| :--- | :--- | :--- |
| *Campos de Credenciais* | Segurança | Autenticação para acesso aos dados estratégicos da planta. |
| *Recuperação de Senha* | Usabilidade | Reduz atrito no acesso, permitindo recuperação autônoma sem depender de TI. |

<p align="center">
    <em>Página de login</em> <br>
    <img src="../../assets/sprint3/Login - 1.png" width="800"> <br>
    <em>Autoria própria (2025)</em>
</p>


## 2. Dashboard de Gestão e Alertas (Visão Geral)

*Objetivo:* Painel central onde Renato inicia seu dia. Atende principalmente à necessidade de *monitoramento de KPIs (US3)* e *gestão de crises via alertas (US2)*.

### Estrutura e Justificativa
| Elemento | Conexão com User Stories | Justificativa Funcional |
| :--- | :--- | :--- |
| *Sidebar de Alertas (Direita)* | *US2 - Alertas automáticos* | Exibe notificações críticas em tempo real. Permite que Renato aja rapidamente para evitar ineficiência na linha. |
| *Gráfico "Peças" (Gauge)* | *US1 - Visualização Real Time* | Mostra a relação entre "Previsto vs Usado", permitindo identificar rapidamente se o consumo está de acordo com o planejado. |
| *Gráfico "Carros Produzidos"* | *US3 - Indicadores de Desempenho* | Conecta a logística à produção. Renato precisa saber o ritmo da produção para ajustar a reposição de peças. |
| *Tabela de Status (M100)* | *US1 - Visualização de Carros na linha* | Lista dos principais itens/SKUs monitorados e seu status atual. |

*Fluxo de Uso:*
1. Renato acessa o Dashboard.
2. Identifica um alerta vermelho na sidebar (US2).
3. Clica no alerta para ser direcionado aos detalhes do item crítico.

<p align="center">
    <em>Página da linha de produção</em> <br>
    <img src="../../assets/sprint3/Desktop - 2.png" width="800"> <br>
    <em>Autoria própria (2025)</em>
</p>



## 3. Monitoramento da Linha (Impacto do Estoque)

*Objetivo:* Permitir que Renato visualize o impacto do estoque na linha de montagem. Se falta peça, a linha para. Essa tela conecta a logística à operação da fábrica.

### Estrutura e Justificativa
| Elemento | Conexão com User Stories | Justificativa Funcional |
| :--- | :--- | :--- |
| *Heatmap (Tempo na Estação)* | *US3 - Indicadores (Eficiência)* | Mostra visualmente se alguma estação está com o carro parado acima do tempo médio (vermelho). Para a logística, isso pode indicar necessidade de aumentar o estoque de forma pontual, se esse comportamento for constante. |
| *Status da Arquitetura* | *Jornada (Dores)* | Elimina a necessidade de verificação manual. O sistema informa automaticamente se a coleta de dados está ativa, garantindo a eficiência da linha e, consequentemente, o controle do estoque. |

<p align="center">
    <em>Página de IOT</em> <br>
    <img src="../../assets/sprint3/Desktop - 1.png" width="800"> <br>
    <em>Autoria própria (2025)</em>
</p>


## 4. Analytics e Histórico de Estoque

*Objetivo:* Tela dedicada à análise profunda de dados, atendendo à necessidade de *previsibilidade (US4)* e detalhamento de *estoque por período (US1)*.

### Estrutura e Justificativa
| Elemento | Conexão com User Stories | Justificativa Funcional |
| :--- | :--- | :--- |
| *Gráfico Principal (Linha)* | *US4 - Histórico de Movimentação* | Exibe as curvas de entrada e saída de peças ao longo do tempo, permitindo identificar padrões de consumo e sazonalidade. |
| *Filtros de Período (D/M/A)* | *US1 - Filtragem de Dados* | Permite que Renato alterne a visualização entre dados do dia e do ano, conforme critérios de aceite da US1. |
| *Índice de Rejeição* | *US3 - Indicadores de Qualidade* | Monitora peças defeituosas. Alto índice de rejeição exige reposição mais rápida do estoque (logística reversa). |
| *Tooltip Interativo* | *US4 - Detalhes* | Ao passar o mouse sobre o gráfico, Renato vê o número exato do consumo em uma data específica. |

<p align="center">
    <em>Página de IOT</em> <br>
    <img src="../../assets/sprint3/Desktop - 3.png" width="800"> <br>
    <em>Autoria própria (2025)</em>
</p>


## Conclusão
Os wireframes desenvolvidos representam toda a jornada operacional de Renato dentro da solução, desde o primeiro contato com o sistema até as análises mais profundas. A experiência começa no Dashboard, onde ele visualiza rapidamente o estado geral da operação, recebe alertas críticos e identifica possíveis riscos de ruptura sem precisar navegar por múltiplas telas. Em seguida, ao avançar para o Monitoramento da Linha, Renato consegue investigar com mais precisão o que está acontecendo na produção, entendendo de forma visual como o estoque impacta diretamente cada estação e quais SKUs demandam atenção imediata. Por fim, na área de Analytics, ele tem acesso a uma visão estratégica que permite analisar o histórico de consumo, identificar padrões e planejar com maior previsibilidade as compras e reposições.

Essa sequência, entre monitoramento, diagnóstico e planejamento, cobre integralmente as principais necessidades identificadas na Jornada do Usuário e nas User Stories. Ao centralizar informações essenciais para a Persona, a solução entrega a Renato uma operação mais eficiente, proativa e sustentada por dados, reduzindo o risco de paradas na linha de montagem, melhorando o controle do estoque e fortalecendo as tomadas de decisão.
