# Correção Direcionada ao Grupo G02 — Arquitetura IoT (Barema + Aulas)

Arquivos analisados: `docs/Sprint 2/Arquitetura-IoT-Projeto.md`, diagrama `assets/sprint2/ArquiteturaIoT.png`. Referência às aulas (Docusaurus): Aula 02 (precificação), 03 (componentes/protocolos), 04 (segurança), 05 (coleta), 06 (pipeline).

## Entregável e estrutura (nomenclatura exigida)
- Status: Atende parcialmente.
- Renomear o arquivo para `docs/arquitetura-iot-projeto.md` (atualmente `docs/Sprint 2/Arquitetura-IoT-Projeto.md`).
- Publicar a fonte do diagrama em `.drawio` dentro de `docs/` (hoje há `.png` em `assets/sprint2`).

## Feedback por ponto do barema
1) Definição clara da arquitetura (componentes) — Atende parcialmente
- Camadas bem descritas (sensores/PLCs/gateway FIS-IoT). Faltam métricas de volumetria (eventos/h, throughput) e uma tabela de decisão de protocolos.

2) Precificação nos cenários — Atende parcialmente
- Textos e alguns valores presentes; incluir premissas (volumes, descontos corporativos) e fontes/datas; montar tabelas por cenário.

3) Impacto em fluxo de caixa e logística — Atende parcialmente
- Boa discussão; faltou gráfico de desembolso mensal (12–24m) e análise de sensibilidade (ex.: ±15% câmbio/lead time).

4) Arquitetura no contexto administrativo — Atende
- Explica padrões e acordos institucionais de compatibilidade e homologação.

5) Responsabilidades e viabilidade — Atende parcialmente
- Responsabilidades citadas; consolidar quadro Fornecedor×Camada×SLA/MTTR com critérios de viabilidade operacional.

6) Diagrama draw.io — Não atende totalmente
- PNG ok; publicar `.drawio` e incluir legendas de protocolo, direção de fluxo e ACLs.

7) Coerência funcionalidades × objetivos — Atende
- Alinhado ao objetivo de rastreabilidade/qualidade e criação de dashboards.

8) Documentação técnica — Atende parcialmente
- Boa base textual; faltam tabelas consolidadas de custos e links das fontes.

9) Contexto brasileiro — Atende parcialmente
- Importação e certificações citadas; reforçar ANATEL/INMETRO e práticas de estoque técnico.

10) Justificativa final de benefícios — Atende
- Benefícios bem relacionados com a operação e qualidade.

Nota final (média): 8.2

## Ações prioritárias
- Padronizar nome/local e subir `.drawio` com legenda.
- Incluir seções: Segurança (mTLS/PKI/ACL/STRIDE), Coleta (QoS/tópicos/buffer/backfill), Pipeline (B/S/G/Schema/idempotência/watermark/DQ), SLOs.
- Completar precificação com tabelas por cenário, premissas, fontes e cashflow mensal.
