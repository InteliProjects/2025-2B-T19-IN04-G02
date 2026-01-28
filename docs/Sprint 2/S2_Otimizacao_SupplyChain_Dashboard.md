
# S2_Otimizacao_SupplyChain.md

### Plano de otimização de processos na cadeia de suprimentos 


## 1. Introdução

Um plano de otimização de processos na cadeia de suprimentos consiste em uma série de ações a fim de melhorar os processos da cadeia de suprimentos como um todo. Inicialmente, é de suma importância que os processos sejam minuciosamente identificados e detalhado, a fim de encontrar gargalos operacionais e revertê-los, buscando uma melhor eficiência e tornando o fluxo mais rápido, previsível e econômico. Os objetivos e benefícios desse planejamento são inúmeros, por isso, eles estão inteiramente conectados com o modelo de negócio em questão. No caso do setor automobilístico, o impacto ideal na cadeia de suprimentos recai sobre a diminuição de custos operacionais e estoques, aumento da precisão da previsão do uso de peças, detecção e correção de gargalos em tempo real por meio de monitoramento e alertas, além de tornar os processos mais flexíveis frente a variações de demanda ou rupturas de fornecimento.

Entre os principais benefícios de um plano de otimização estão a melhoria da produtividade, a redução de desperdícios e retrabalhos, o aumento da confiabilidade nas entregas e a agilidade na tomada de decisão baseada em dados. Além disso, a integração entre setores e parceiros da cadeia promove maior visibilidade e transparência nas operações, contribuindo para uma gestão mais estratégica e sustentável. Desse modo, o plano não apenas melhora o desempenho operacional, mas também fortalece a competitividade e a capacidade de adaptação da organização diante das mudanças do mercado.

A técnica de resolução escolhida pela equipe para a otimização de estoque foi a Programação Linear (PL). Essa abordagem foi definida considerando o contexto da parceria com a Volkswagen, que busca controlar e planejar o estoque de rodas com maior eficiência.
Atualmente, a empresa enfrenta desafios relacionados à falta de sincronização entre a demanda da linha de produção e o fornecimento de peças, causados por atrasos logísticos, falhas de comunicação com fornecedores e variações imprevistas no consumo. Esses fatores geram custos adicionais de armazenagem e uso ineficiente de recursos.
Nesse contexto, o objetivo principal do plano é minimizar o custo total de operação do sistema de suprimentos, garantindo o abastecimento ideal das estações de montagem sem gerar excedentes ou faltas de peças.
A Programação Linear foi escolhida por ser uma técnica amplamente utilizada em pesquisa operacional, permitindo representar matematicamente problemas de decisão por meio de uma função objetivo (como minimizar custos ou maximizar eficiência) e restrições lineares (como capacidade de estoque, demanda mínima e tempo disponível de montagem).
Além disso, a PL apresenta fácil uso computacional, podendo ser implementada em Python com bibliotecas como PuLP, o que facilita a integração com o sistema IoT da empresa. Assim, a utilização dessa técnica permite propor soluções precisas e rápidas, apoiando a tomada de decisão e aumentando a eficiência do processo de suprimentos da Volkswagen.


## 2. Problema do processo e parâmetros utilizados
O problema abordado é o planejamento ótimo de estoque de rodas para o modelo Volkswagen Nivus, a partir de dados reais e restrições de capacidade, tempo e demanda.
O sistema IoT será responsável por coletar e atualizar automaticamente as informações de estoque, tempos de montagem e demandas, alimentando o modelo de otimização desenvolvido em Python. O modelo algébrico desenvolvido tem como objetivo minimizar o custo total de estoque, garantindo o abastecimento mínimo sem gerar excedentes desnecessários.

### 2.1 Técnica de resolução e justificativa
A técnica escolhida para a resolução do problema foi a Programação Linear (PL). Essa abordagem se mostrou a mais adequada, pois permite representar o problema de forma matemática e estruturada, traduzindo as decisões operacionais em expressões algébricas que podem ser resolvidas de maneira precisa por meio de métodos computacionais.
Além disso, a Programação Linear é altamente indicada para problemas de alocação de recursos e controle de produção, como é o caso do gerenciamento de estoques na Volkswagen, em que é necessário equilibrar custos, demandas e capacidades de montagem dentro de limites bem definidos.
Por fim, a Programação Linear possibilita testar diferentes cenários e restrições de forma flexível e rápida, o que é essencial para avaliar o impacto de variações nos custos, na capacidade de armazenamento ou na demanda, oferecendo uma ferramenta poderosa de apoio à tomada de decisão estratégica.


### 2.2 Modelo algébrico
**Variáveis de decisão**

x₁: Quantidade de rodas tipo 1 (NIVUS 1.0 PACOMFO 94 A6F)

x₂: Quantidade de rodas tipo 2 (NIVUS 1.0 PAHIGH 94 A6F)

x₃: Quantidade de rodas tipo 3 (NIVUS 1.0 PASENSE 94 A6F)

### **2.2.1.Função objetivo**

O modelo tem como objetivo minimizar o custo total de armazenamento das rodas, considerando o custo unitário de cada tipo:

 **Minimizar Z= 260x1 + 290x2 + 110x3**

onde:

260, 290 e 110 representam os custos definidos para cada tipo de roda.

Para a definição desses custos, a equipe realizou uma pesquisa detalhada em fontes de mercado, buscando identificar o preço médio das rodas utilizadas. A partir desses valores, foi aplicada uma margem de lucro entre 40% e 50%, conforme práticas comuns no setor automotivo. Essa abordagem permitiu determinar custos realistas e coerentes com o contexto de produção e armazenamento da Volkswagen.

Os valores definidos foram:

Roda 1: preço de mercado de aproximadamente R$ 500, resultando em um custo definido de R$ 260.

Roda 2: preço de mercado médio de R$ 550, com custo definido de R$ 290.

Roda 3: preço de mercado de cerca de R$ 200, e custo definido de R$ 110.

Dessa forma, a função objetivo representa de maneira fiel o custo total de armazenamento considerando parâmetros econômicos e técnicos fundamentados em pesquisa de mercado.

### **2.2.2.Restrições**

### **1.Capacidade máxima de estoque:**

 **𝑥
1
+
𝑥
2
+
𝑥
3
≤
4125** 

Esse valor foi calculado com base na capacidade total de 22.000 rodas, dividida proporcionalmente entre os 16 tipos existentes, resultando em um limite de 4.125 rodas para os três tipos considerados no modelo.

### **2.Demanda mínima por tipo de roda:**

**x1 ≥ 90**

**x2 ≥ 130**

**x3 ≥ 165**
	
  ​
Essas restrições garantem que o número mínimo de rodas produzidas atenda à demanda média estimada para o período de 5 dias úteis. Para estimar a demanda máxima, a equipe consultou a base de dados enviada pelo parceiro. Esses dados mostram cada tipo de roda utilizada pela empresa num intervalo de tempo de 57 dias. Para facilitar o cálculo, aproximamos para 60 dias. Então, detectamos o número de vezes que cada tipo de roda aparecia nessa base de dados. Com isso, chegamos pudemos estimar que, se uma roda foi trabalhada X números de vezes em 60 dias, mediante uma regra de três poderíamos encontrar o número de vezes que ela é trabalhada no nosso intervalo de 5 dias.  No modelo, utilizamos o valor de maior ou igual, pois é necessário que sejam montadas pelo menos 90 rodas desse tipo. Logo, a minimização do custo deveria seguir essa restrição. Aplicando, temos:

- Roda 1: 

Foi trabalhada 1.091 vezes em 60 dias. 

**Aplicando na regra de três:** 1.091 * 5 / 60 = 90,9

**Conclusão:** demanda mínima da Roda 1 >= 90.

- Roda 2: 

Foi trabalhada 1.553 vezes em 60 dias.

**Aplicando na regra de três, temos:** 1.553 * 5 / 60 = 129,4

**Conclusão**: demanda mínima da Roda 1 >= 130

- Roda 3:

Foi trabalhada 1.972 vezes em 60 dias.

**Aplicando na regra de três, temos:** 1.972 * 5 / 60 = 164,3

**Conclusão:** demanda mínima da Roda 1 >= 165


### **3.Tempo total de montagem disponível:**


2𝑥1 + 2𝑥2 + 𝑥3 ≤ 900


Para definir o tempo de montagem, a equipe fez uma pesquisa profunda para estimar a quantidade de minutos necessários para a produção de cada tipo de roda. Chegamos à estimativa que um tempo de 2 a 6 minutos era bastante realista para rodas de liga leve. Para rodas de aço, esse tempo diminui para o intervalo de 1 a 3 minutos, pois são mais simples de serem montadas. Assim, para as rodas de liga leve, atribuímos 2 minutos. Já para as rodas de aço, consideramos 1 minuto.

### **4.Não negatividade:**

𝑥
1
,
𝑥
2
,
𝑥
3
≥
0


A não-negatividade foi utilizada, pois é impossível que exista uma quantidade negativa de rodas montadas, logo, o modelo deve desconsiderar valores menores que zero.


### 2.3 Solução Ótima

Após a execução do modelo de Programação Linear no PuLP, obteve-se uma solução ótima para o problema de minimização dos custos de armazenamento de rodas.

O status do modelo foi Optimal, indicando que todas as restrições foram atendidas e o custo total mínimo foi alcançado.

**Resultados obtidos:**

| Variável  | Tipo de roda            | Quantidade ótima | Custo unitário (R$) | Custo total (R$) |
| --------- | ----------------------- | ---------------- | ------------------- | ---------------- |
| $x_1$     | C1Y – Roda de Liga Leve | 90               | 260                 | 23.400           |
| $x_2$     | C4W – Roda de Liga Leve | 130              | 290                 | 37.700           |
| $x_3$     | C5N – Roda de Aço       | 165              | 110                 | 18.150           |
| **Total** | —                       | —                | —                   | **79.250**       |

**Interpretação:**

O modelo sugere que a produção ideal é composta por 90 unidades do tipo C1Y, 130 unidades do tipo C4W e 165 unidades do tipo C5N, resultando em um custo total mínimo de R$ 79.250,00.

Observa-se que o custo mínimo é atingido exatamente no ponto em que a demanda mínima de cada tipo de roda é atendida, o que indica que a Volkswagen já opera com um modelo de suprimentos altamente otimizado. Isso demonstra que o planejamento atual da empresa é eficiente, pois consegue manter o equilíbrio entre o atendimento da demanda e a minimização dos custos de estoque, evitando excedentes e desperdícios.

Essa alocação garante o abastecimento contínuo das linhas de montagem e respeita todas as restrições de capacidade e tempo de produção disponíveis, otimizando o uso de recursos e reforçando a eficiência do sistema logístico e produtivo da fábrica.

### 2.4 Análise de Sensibilidade

Após a obtenção da solução ótima, foi realizada a análise de sensibilidade com o objetivo de avaliar a robustez do modelo de otimização e compreender como variações nos parâmetros poderiam impactar o resultado obtido. Essa análise também inclui o teste de folga, que identifica quais restrições estão ativas e quais ainda possuem margem de ajuste.

### 2.4.1.Teste de Folga

Com base na solução ótima, o modelo apresentou os seguintes resultados para as restrições:

| Restrição                    | Expressão              | Valor obtido | Limite | Folga | Status    |
| ---------------------------- | ---------------------- | ------------ | ------ | ----- | --------- |
| Capacidade máxima de estoque | x₁ + x₂ + x₃ ≤ 4125    | 385          | 4125   | 3740  | Não ativa |
| Tempo total de montagem      | 2x₁ + 2x₂ + 1x₃ ≤ 2400 | 605          | 2400   | 1795  | Não ativa |
| Demanda mínima – Roda 1      | x₁ ≥ 90                | 90           | 90     | 0     | **Ativa** |
| Demanda mínima – Roda 2      | x₂ ≥ 130               | 130          | 130    | 0     | **Ativa** |
| Demanda mínima – Roda 3      | x₃ ≥ 165               | 165          | 165    | 0     | **Ativa** |


**Interpretação das Folgas**

A análise de folga mostra que as restrições de demanda mínima são todas ativas, ou seja, o modelo atingiu exatamente o limite mínimo exigido para cada tipo de roda. Isso reforça que o custo mínimo total é alcançado no ponto em que a produção atende apenas o necessário para suprir a demanda, sem gerar excedentes.

Já as restrições de capacidade máxima e tempo de montagem apresentam folgas elevadas, o que significa que ainda há recursos ociosos (espaço de armazenamento e tempo disponível). Isso indica que a fábrica possui margem operacional para absorver aumentos de demanda ou mudanças na linha sem comprometer a eficiência.

### 2.4.2.Teste de Cenário: Aumento da Demanda

Para avaliar a sensibilidade do modelo, simulou-se um cenário alternativo em que a demanda mínima aumentou em 10% para cada tipo de roda. Os novos valores mínimos são:

- Roda 1: 99 unidades

- Roda 2: 143 unidades

- Roda 3: 182 unidades

Ao aplicar esses valores, o custo total mínimo estimado passa de R$ 79.250,00 para aproximadamente R$ 87.175,00, representando um aumento de cerca de 10% nos custos totais.

Essa variação é linear e proporcional, o que confirma que o modelo é estável e consistente com a realidade, respondendo de forma previsível às mudanças nos parâmetros.

**Conclusão da Análise de Sensibilidade**

A análise de sensibilidade demonstra que o modelo desenvolvido apresenta alta robustez frente a pequenas variações nos parâmetros utilizados. Isso significa que alterações moderadas em fatores como custos unitários, capacidade de montagem ou tempo disponível não comprometem a validade da solução ótima obtida, garantindo estabilidade e confiabilidade ao processo de decisão.

Observa-se que as restrições críticas do modelo são aquelas relacionadas às demandas mínimas de produção, pois são elas que determinam diretamente o ponto ótimo encontrado. Em outras palavras, o custo mínimo total é atingido exatamente quando essas demandas mínimas são atendidas, o que evidencia que o sistema já opera de forma eficiente, sem excedentes de produção.

Além disso, foi constatado que há margem operacional disponível no que se refere à capacidade produtiva e ao tempo de montagem. Isso indica que, caso a Volkswagen precise aumentar a produção para atender a uma nova demanda, o sistema possui flexibilidade suficiente para acomodar esse crescimento sem necessidade imediata de investimentos adicionais em recursos.

Por fim, verificou-se que o custo ótimo varia de forma linear com o aumento da demanda, o que está em plena conformidade com o comportamento esperado de modelos de Programação Linear. Esse resultado reforça a consistência e coerência matemática do modelo aplicado.


