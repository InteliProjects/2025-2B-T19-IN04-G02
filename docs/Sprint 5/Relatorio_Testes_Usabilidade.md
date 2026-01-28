# Teste de Usabilidade

Os testes de usabilidade foram realizados no dia 11/12/2025, durante a aula, na sala de aula do Inteli, com o objetivo de avaliar a experiência de uso da dashboard desenvolvida ao longo do projeto. Para isso, foi reunido um grupo de alunos que interagiram com a solução, simulando o uso real do sistema.

Participaram dos testes os alunos Mauri, Mike, Adriana e Caio, que realizaram tarefas previamente definidas na interface. A escolha dos participantes permitiu observar diferentes níveis de familiaridade com a solução, contribuindo para a identificação de problemas reais de usabilidade.

O principal objetivo da realização desses testes foi verificar se a dashboard é compreensível, funcional e capaz de apoiar a tomada de decisão dos usuários, além de identificar falhas de interação, dificuldades de compreensão e problemas técnicos que impactam a confiabilidade das informações apresentadas.

Abaixo estão registradas duas imagens referentes à realização dos testes de usabilidade, que mostram a interação dos alunos com o dashboard durante a execução dos tstes. As imagens são referentes a planilha onde escrevemos tudo a respeito dos 3 testes feitos. Logo em seguida, encontra-se o link de acesso a planilha completa dos testes.

![image](https://res.cloudinary.com/dpks4ergy/image/upload/v1765908099/Captura_de_Tela_2025-12-16_%C3%A0s_14.51.17_qxprdr.png)

![image](https://res.cloudinary.com/dpks4ergy/image/upload/v1765908098/Captura_de_Tela_2025-12-16_%C3%A0s_14.52.21_hyo2uu.png)

### Link planilha:

https://docs.google.com/spreadsheets/d/104nYUQQBZC_tx9ZHZCx0OoGi7OBvLSqVhNB-XK1EOk0/edit?usp=sharing

A partir das sessões de teste, foram registradas ocorrências que impactam diretamente a experiência do usuário e a confiabilidade da dashboard. As ocorrências foram classificadas de acordo com a severidade e analisadas quanto às possibilidades de correção futura.

## Ocorrências

### Ocorrência 1 – Filtro não atualiza o gráfico
*Tarefa:* 1  
*Severidade:* Alta  

Durante os testes, foi observado que, ao aplicar um filtro, alguns gráficos do dashboard não eram atualizados. Isso ocorre porque nem todos os gráficos da solução utilizam filtros dinâmicos, alguns foram desenvolvidos para apresentar informações gerais e, portanto, não respondem as mudanças de filtro.

*Plano de ação:* este comportamento será mantido, pois faz parte da definição atual da dashboard. Como melhoria futura, poderá ser avaliada a inclusão de uma indicação visual informando quais gráficos são ou não impactados pelos filtros, para reduzir confusão do usuário.

---

### Ocorrência 2 – Dificuldade de compreensão entre “model” e “stage”
*Tarefa:* 1  
*Severidade:* Baixa  

Alguns usuários demonstraram dúvida em relação a diferença entre os termos “model” e “stage”, sendo um problema de compreensão da interface, principalmente para usuários com menor familiaridade com o contexto da linha de produção.

*Plano de ação:* este problema será resolvido na versão atual da solução. Os nomes dos filtros serão alterados para termos mais intuitivos e de fácil compreensão, facilitando o entendimento imediato por parte do usuário.

---

### Ocorrência 3 – Erro no gráfico C1Y
*Tarefa:* 2  
*Severidade:* Alta  

Durante a interação com o gráfico C1Y, foi identificado um erro de exibição, no qual informações duplicadas aparecem ao passar o cursor sobre os dados. Apesar do impacto visual, o problema não impede a visualização geral do gráfico.

*Plano de ação:* a correção desse erro será planejada para versões futuras do projeto. No momento, a prioridade do grupo é a entrega de uma dashboard completa e funcional, optando por adiar esse ajuste.

---

### Ocorrência 4 – Gráfico não atualiza ao mudar o modelo
*Tarefa:* 3  
*Severidade:* Alta  

Foi observado que, ao alterar o modelo selecionado, alguns gráficos não atualizam seus dados. Assim como na Ocorrência 1, isso acontece porque determinados gráficos do dashboard não utilizam filtros de modelo, apresentando dados consolidados.

*Plano de ação:* esse comportamento será mantido na versão atual. Em versões futuras, poderá ser avaliada a padronização dos gráficos ou a inclusão de indicações visuais que deixem claro quais gráficos respondem aos filtros.

---

### Validação da Solução

Os testes de usabilidade permitiram validar que, ao longo das dez semanas de desenvolvimento, foi possível construir uma dashboard funcional, capaz de centralizar informações relevantes da linha de produção, apresentar alertas e indicadores e apoiar a análise de dados para tomada de decisão.

Apesar das melhorias necessárias identificadas, os testes demonstraram que a solução atende aos objetivos principais do projeto, apresentando uma estrutura compreensível, navegação viável e potencial de uso em um contexto real. As ocorrências levantadas servem como base para a evolução contínua da interface e para o aprimoramento da experiência do usuário em versões futuras da dashboard.