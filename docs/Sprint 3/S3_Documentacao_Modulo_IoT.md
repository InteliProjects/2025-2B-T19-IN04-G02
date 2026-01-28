# Documentação do Módulo de Conexão IoT

## 1. Módulo de Conexão IoT

**Índice**

1. [Visão Geral](#visão-geral)
2. [Arquitetura do Sistema](#arquitetura-do-sistema)
3. [Coleta de Dados IoT](#coleta-de-dados-iot)
4. [Organização dos Dados em Tabelas](#organização-dos-dados-em-tabelas)
5. [Armazenamento](#armazenamento)
6. [Tratamento de Erros](#tratamento-de-erros)
7. [Fluxo de Dados](#fluxo-de-dados)
8. [Eficiência e Boas Práticas](#eficiência-e-boas-práticas)
9. [Referências](#referências)

O módulo de conexão IoT implementa um sistema completo de coleta, organização e armazenamento de dados provenientes da linha de produção de veículos da Volkswagen. O sistema recebe dados de sensores e dispositivos industriais através do protocolo RabbitMQ, processa e estrutura essas informações, e persiste em banco de dados PostgreSQL (Supabase) de forma escalável e confiável.

### Componentes Principais

- **Coleta**: Consumidor RabbitMQ que recebe mensagens de dispositivos IoT
- **Organização**: Transformação e estruturação dos dados em formato relacional normalizado
- **Armazenamento**: Persistência em PostgreSQL com integridade referencial e índices otimizados

## 2. Arquitetura do Sistema

A arquitetura do sistema é composta por três camadas principais: dispositivos IoT na linha de produção, message broker RabbitMQ para intermediar a comunicação, e o módulo de processamento que consome mensagens e persiste dados no banco PostgreSQL. O diagrama abaixo ilustra o fluxo completo de comunicação e processamento.

```
┌─────────────────────────────────────────────────────────────┐
│                    DISPOSITIVOS IoT                         │
│  (Sensores, PLCs, Controladores Industriais)                │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ Dados de Telemetria
                     │ (JSON via RabbitMQ)
                     ▼
┌─────────────────────────────────────────────────────────────┐
│              GATEWAY / MESSAGE BROKER                       │
│                    RabbitMQ                                 │
│              Fila: grupo2 (durable)                         │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ Mensagens JSON
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│              MÓDULO DE PROCESSAMENTO                        │
│                    main.py                                  │
│  • Recebe mensagens da fila RabbitMQ                        │
│  • Valida e transforma dados                                │
│  • Organiza em estruturas normalizadas                      │
│  • Insere em múltiplas tabelas relacionadas                 │
└────────────────────┬────────────────────────────────────────┘
                     │
                     │ Inserções SQL
                     │
                     ▼
┌─────────────────────────────────────────────────────────────┐
│              BANCO DE DADOS                                 │
│            PostgreSQL (Supabase)                            │
│  • modelos_veiculo                                          │
│  • veiculos_produzidos                                      │
│  • eventos_montagem                                         │
│  • pecas_por_veiculo                                        │
│  • rodas                                                    │
└─────────────────────────────────────────────────────────────┘
```

## 3. Coleta de Dados IoT

A coleta de dados é realizada através do protocolo RabbitMQ, que atua como message broker entre os dispositivos IoT da linha de produção e o módulo de processamento. O sistema implementa configurações de conectividade robustas, processamento assíncrono e mecanismos de confiabilidade para garantir a integridade dos dados coletados.

### 3.1. Protocolo e Conectividade

O sistema utiliza **RabbitMQ** (RABBITMQ, 2025) como message broker para receber dados de dispositivos IoT. Esta escolha garante:

- **Conexões Estáveis**: RabbitMQ implementa heartbeat (600s) e timeout de conexão bloqueada (300s)
- **Segurança**: Autenticação via credenciais (usuário/senha)
- **Confiabilidade**: Fila durável (`durable=True`) que persiste mensagens mesmo em caso de reinicialização
- **Escalabilidade**: Suporte a múltiplos consumidores e processamento assíncrono

### 3.2. Configuração de Conexão

As credenciais e parâmetros de conexão com o RabbitMQ são configurados por meio de variáveis de ambiente, seguindo boas práticas de segurança e evitando o versionamento de informações sensíveis no código-fonte.

O módulo utiliza a biblioteca `python-dotenv` para carregar automaticamente as variáveis definidas em um arquivo `.env` no ambiente de execução.


```python
from dotenv import load_dotenv
import os

load_dotenv()

RABBITMQ_HOST = os.getenv("RABBITMQ_HOST")
RABBITMQ_PORT = int(os.getenv("RABBITMQ_PORT", 5672))
RABBITMQ_USER = os.getenv("RABBITMQ_USER")
RABBITMQ_PASS = os.getenv("RABBITMQ_PASS")
QUEUE_NAME = os.getenv("QUEUE_NAME")

```
### 3.3. Características da Coleta

1. **Processamento Assíncrono**: Mensagens são processadas de forma assíncrona, permitindo alta taxa de throughput
2. **QoS (Quality of Service)**: Configurado para processar uma mensagem por vez (`prefetch_count=1`), garantindo processamento ordenado
3. **Confirmação Manual (ACK)**: Mensagens são confirmadas apenas após processamento bem-sucedido, evitando perda de dados
4. **Requeue em Falhas**: Mensagens com erro são reenviadas à fila para nova tentativa (`requeue=True`)

### Formato dos Dados Recebidos

As mensagens chegam em formato JSON contendo informações sobre veículos em produção:

```json
{
  "PIN": "7286039",
  "MODEL": "R222Q5",
  "MODELO": "Track 1.0 62cv M5F",
  "MDY": "2027",
  "SPJ": "2025",
  "COR": "2R",
  "PAIS": "LRV:AV1 MSF:AW0 AUS:A8A",
  "PR": "BLB:B1D TPL:B41 ASG:EA0 RAD:123 SIB:456",
  "stage": "M100",
  "original_stage_timestamp": "2025-11-12-05.36.00.020129",
  "RAD": "123",
  "FAMILIA": "A"
}
```

## 4. Organização dos Dados em Tabelas

Os dados coletados são organizados em um modelo relacional normalizado composto por cinco tabelas principais. A normalização aplicada elimina redundâncias, garante integridade referencial e otimiza o armazenamento. Os relacionamentos entre tabelas são estabelecidos através de chaves primárias e campos de referência, permitindo consultas eficientes e rastreabilidade completa dos dados.

### 4.1 Estrutura Relacional Normalizada

O sistema organiza os dados em **5 tabelas principais**, seguindo princípios de normalização para evitar redundância e garantir integridade:

#### 4.1.1. **modelos_veiculo** (Dimensão de Modelos)

Armazena informações sobre os modelos de veículos produzidos.

```sql
CREATE TABLE modelos_veiculo (
    model TEXT PRIMARY KEY,      
    descricao TEXT                
);
```

**Características**:
- **Chave Primária**: `model` (garante unicidade)
- **Normalização**: Evita duplicação de descrições de modelos
- **Integridade**: `ON CONFLICT DO NOTHING` previne inserções duplicadas

#### 4.1.2. **veiculos_produzidos** (Fato Principal)

Tabela central que armazena informações sobre cada veículo produzido.

```sql
CREATE TABLE veiculos_produzidos (
    id BIGSERIAL PRIMARY KEY,
    pin TEXT UNIQUE NOT NULL,     
    model TEXT,                   
    modelo TEXT,                  
    cor TEXT,
    pais TEXT,
    spj TEXT,
    mdy TEXT,
    pr TEXT,
    origem TEXT DEFAULT 'fila_grupo2',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT TIMEZONE('utc', NOW())
);
```

**Características**:
- **Chave Primária**: `id` (auto-incremento)
- **Chave Única**: `pin` (garante que cada veículo seja único)
- **Índices**: Criados em `pin`, `model`, `cor`, `created_at` para otimizar consultas
- **Rastreabilidade**: Campo `origem` identifica a fonte dos dados
- **Timestamp**: `created_at` registra quando o registro foi criado

#### 4.1.3. **eventos_montagem** (Fato de Eventos)

Registra cada etapa do processo de montagem do veículo.

```sql
CREATE TABLE eventos_montagem (
    id BIGSERIAL PRIMARY KEY,
    pin TEXT NOT NULL,            
    etapa TEXT NOT NULL,          
    timestamp_evento TEXT NOT NULL, 
    origem TEXT DEFAULT 'mqtt',
    created_at TIMESTAMP WITH TIME ZONE DEFAULT TIMEZONE('utc', NOW())
);
```

**Características**:
- **Chave Primária**: `id` (auto-incremento)
- **Índices**: Em `pin`, `etapa`, `created_at` para consultas eficientes
- **Histórico**: Permite rastrear todo o processo de montagem de um veículo
- **Temporalidade**: Armazena timestamp original do evento e timestamp de inserção

#### 4.1.4. **pecas_por_veiculo** (Fato de Peças)

Registra as peças utilizadas em cada veículo, com rastreabilidade de lotes.

```sql
CREATE TABLE pecas_por_veiculo (
    id BIGSERIAL PRIMARY KEY,
    pin TEXT NOT NULL,           
    codigo_peca TEXT NOT NULL,   
    lote TEXT,                    
    status TEXT,
    created_at TIMESTAMP WITH TIME ZONE DEFAULT TIMEZONE('utc', NOW())
);
```

**Características**:
- **Chave Primária**: `id` (auto-incremento)
- **Índice**: Em `pin` para consultas rápidas por veículo
- **Rastreabilidade**: Permite rastrear origem de peças (lote)
- **Filtragem Inteligente**: Apenas peças de interesse são armazenadas (RAD, SIB, FEU, GNF, HIS, KOV, LER, SHA, SIE, VOS)

#### 4.1.5. **rodas** (Dimensão de Rodas)

Armazena informações sobre rodas associadas a modelos de veículos.

```sql
CREATE TABLE rodas (
    modelo TEXT,
    familia TEXT,
    rad TEXT,
    PRIMARY KEY (modelo, rad)    
);
```

**Características**:
- **Chave Primária Composta**: `(modelo, rad)` garante unicidade da combinação
- **Normalização**: Evita duplicação de informações de rodas por modelo
- **Integridade**: `ON CONFLICT DO NOTHING` previne duplicatas

### 4.2. Relacionamentos entre Tabelas

```
veiculos_produzidos (PIN) ──┐
                            │
                            ├──> eventos_montagem (PIN)
                            │
                            └──> pecas_por_veiculo (PIN)

veiculos_produzidos (model) ──> modelos_veiculo (model)

veiculos_produzidos (model) ──> rodas (modelo)
```

### 4.3. Princípios de Normalização Aplicados

1. **1ª Forma Normal (1NF)**: Todos os campos são atômicos (CODD, 1970)
2. **2ª Forma Normal (2NF)**: Dependências funcionais eliminadas (ex: descrição do modelo em tabela separada) (CODD, 1970)
3. **3ª Forma Normal (3NF)**: Eliminação de dependências transitivas (CODD, 1970)
4. **Integridade Referencial**: Chaves estrangeiras implícitas através de campos relacionados (PIN, model) (DATE, 2004)

## 5. Armazenamento

O armazenamento dos dados é realizado no PostgreSQL hospedado no Supabase, utilizando estratégias de inserção transacional, prevenção de duplicatas e otimizações de performance através de índices. O sistema implementa mecanismos de rastreabilidade e auditoria através de timestamps e campos de origem, garantindo a integridade e rastreabilidade dos dados armazenados.

A imagem mostra o modelo relacional usado pelo módulo IoT.

<div align="center">
  <small><strong style="font-size: 12px;">FIGURA 1 – Canvas de Proposta de Valor (IoT Logístico)</strong></small><br>
  <img src="../../assets/sprint3/modelagem.png" alt="Modelagem banco de dados" width="700"/><br>
  <small style="margin-top: 4px; font-size: 10px;">Source: Desenvolvido pelo grupo</small><br>
</div>

### 5.1. Banco de Dados: PostgreSQL (Supabase)

O sistema utiliza **PostgreSQL** (POSTGRESQL, 2025) hospedado no **Supabase** (SUPABASE, 2025) para armazenamento, garantindo:

- **Escalabilidade**: PostgreSQL suporta grandes volumes de dados (POSTGRESQL, 2025)
- **Confiabilidade**: ACID compliance garante consistência transacional (KLEPPMANN, 2017)
- **Rastreabilidade**: Timestamps em UTC para auditoria
- **Performance**: Índices otimizados para consultas analíticas (ELMASRI; NAVATHE, 2019)

### 5.2. Estratégia de Inserção

#### 5.2.1. **Transações Atômicas**

Cada mensagem é processada dentro de uma transação, garantindo que todas as inserções sejam bem-sucedidas ou nenhuma seja persistida:

```python
try:
    insert_model(...)
    insert_veiculo(...)
    insert_evento(...)
    insert_pecas(...)
    conn.commit()
except:
    conn.rollback() 
```

#### 5.2.2. **Prevenção de Duplicatas**

- **`ON CONFLICT DO NOTHING`**: Utilizado em tabelas com chaves únicas para evitar duplicatas
- **Validação de Dados**: Verificações antes da inserção (`if not (pin and stage)`)

#### 5.2.3. **Inserção em Lote**

Para peças e rodas, utiliza-se `executemany()` para inserção em lote, melhorando performance:

```python
cursor.executemany("""
    INSERT INTO pecas_por_veiculo (...)
    VALUES (%s, %s, %s, %s)
""", lista_de_pecas)
```

#### 5.2.4. **Índices para Performance**

Índices criados em campos frequentemente consultados:

- `idx_veiculos_pin`: Consultas por PIN
- `idx_veiculos_model`: Agregações por modelo
- `idx_veiculos_cor`: Filtros por cor
- `idx_veiculos_created_at`: Consultas temporais
- `idx_eventos_pin`: Histórico de eventos por veículo
- `idx_pecas_pin`: Peças por veículo

### 5.3. Rastreabilidade e Auditoria

- **Campo `origem`**: Identifica a fonte dos dados (`fila_grupo2`)
- **Campo `created_at`**: Timestamp UTC de quando o registro foi criado
- **Campo `timestamp_evento`**: Preserva timestamp original do evento IoT

## 6. Tratamento de Erros

O sistema implementa múltiplas camadas de tratamento de erros para garantir robustez e confiabilidade na operação contínua (HUNT; THOMAS, 2019). As estratégias abrangem desde erros de conexão com banco de dados e message broker até validação de dados e tratamento de mensagens inválidas, com diferentes níveis de tolerância a falhas para cada tipo de erro (HOHPE; WOOLF, 2004).

### 6.1. Estratégias Implementadas

#### 6.1.1. **Tratamento de Erros de Conexão**

```python
def get_db_connection():
    try:
        conn = psycopg2.connect(SUPABASE_DB_URL)
        print("Conectado ao Supabase PostgreSQL")
        return conn
    except Exception as e:
        print(f"Erro ao conectar no Supabase: {e}")
        return None  
```

**Comportamento**: Sistema não inicia se não conseguir conectar ao banco.

#### 6.1.2. **Tratamento de Erros de Inserção**

Cada função de inserção implementa try/except com rollback:

```python
def insert_veiculo(conn, data):
    try:
       
        conn.commit()
        return veiculo_id
    except Exception as e:
        print(f"Erro ao inserir veículo: {e}")
        conn.rollback()  
        return None
```

**Comportamento**: Erros são logados e transação é revertida, mantendo integridade.

#### 6.1.3. **Tratamento de Mensagens Inválidas**

```python
def callback(ch, method, properties, body, db_conn):
    try:
        data = json.loads(body.decode())

        ch.basic_ack(delivery_tag=method.delivery_tag)
    except json.JSONDecodeError as e:
        print(f"Erro JSON: {e}")
        ch.basic_ack(delivery_tag=method.delivery_tag)  
    except Exception as e:
        print(f"Erro ao processar mensagem: {e}")
        ch.basic_nack(delivery_tag=method.delivery_tag, requeue=True)  
```

**Comportamento**:
- **JSON inválido**: Mensagem é descartada (ACK) para evitar loop infinito
- **Erro de processamento**: Mensagem é reenviada à fila (NACK + requeue) para nova tentativa

#### 6.1.4. **Validação de Dados Obrigatórios**

```python
def insert_evento(conn, pin, stage, timestamp_evento):
    if not (pin and stage and timestamp_evento):
        return  
```

**Comportamento**: Validação prévia evita erros de constraint no banco.

#### 6.1.5. **Tratamento de Desconexão RabbitMQ**

```python
try:
   
    channel.start_consuming()
except KeyboardInterrupt:
    print("\nEncerrando consumidor...")
finally:

    if db_conn:
        db_conn.close()
    if connection and connection.is_open:
        connection.close()
```

**Comportamento**: Conexões são sempre fechadas, mesmo em caso de interrupção.

### 6.2. Níveis de Tolerância a Falhas

1. **Nível 1 - Conexão**: Sistema não inicia sem conexão válida
2. **Nível 2 - Mensagem**: Mensagens inválidas são descartadas, válidas com erro são reenviadas
3. **Nível 3 - Transação**: Rollback automático em caso de erro de inserção
4. **Nível 4 - Dados**: Validação prévia evita erros de constraint

## 7. Fluxo de Dados

O fluxo de processamento inicia com a publicação de mensagens JSON pelos dispositivos IoT na fila RabbitMQ e termina com a persistência dos dados no banco PostgreSQL. Cada mensagem passa por etapas de validação, transformação e inserção em múltiplas tabelas relacionadas, garantindo a integridade e rastreabilidade dos dados através de transações atômicas.

### 7.1. Fluxo Completo de Processamento

```
1. DISPOSITIVO IoT
   └─> Publica mensagem JSON na fila RabbitMQ "grupo2"

2. CONSUMIDOR (main.py)
   ├─> Recebe mensagem da fila
   ├─> Decodifica JSON
   ├─> Valida estrutura
   │
   ├─> PROCESSAMENTO PARALELO:
   │   ├─> Insere/atualiza modelo (modelos_veiculo)
   │   ├─> Insere veículo (veiculos_produzidos)
   │   ├─> Insere evento de montagem (eventos_montagem)
   │   ├─> Insere peças (pecas_por_veiculo)
   │   └─> Insere rodas (rodas)
   │
   ├─> COMMIT transação
   └─> ACK mensagem (confirma processamento)

3. BANCO DE DADOS
   └─> Dados persistidos com integridade garantida
```

### 7.2. Sequência de Operações por Mensagem

1. **Validação JSON**: Decodificação e verificação de estrutura
2. **Inserção de Modelo**: `insert_model()` - Garante que modelo existe
3. **Inserção de Veículo**: `insert_veiculo()` - Registro principal
4. **Inserção de Evento**: `insert_evento()` - Histórico de montagem
5. **Inserção de Rodas**: `insert_rodas()` - Se presente na mensagem
6. **Inserção de Peças**: `insert_pecas()` - Extrai e filtra peças do campo PR
7. **Commit**: Persiste todas as alterações
8. **ACK**: Confirma processamento bem-sucedido

## 8. Eficiência e Boas Práticas

O sistema implementa diversas otimizações e boas práticas para garantir alta performance, escalabilidade e manutenibilidade (MARTIN, 2008). As técnicas incluem inserção em lote, uso de context managers para gerenciamento de recursos (PYTHON SOFTWARE FOUNDATION, 2025), índices estratégicos no banco de dados (ELMASRI; NAVATHE, 2019), configuração de QoS no RabbitMQ (RABBITMQ, 2025) e filas duráveis para garantir persistência das mensagens (HOHPE; WOOLF, 2004).

### 8.1. Otimizações Implementadas

#### 8.1.1. **Inserção em Lote (Batch Insert)**

```python
cursor.executemany("""
    INSERT INTO pecas_por_veiculo (...)
    VALUES (%s, %s, %s, %s)
""", lista_de_pecas)
```

**Benefício**: Reduz número de round-trips ao banco, melhorando performance.

#### 8.1.2. **Uso de Context Managers**

```python
with conn.cursor() as cursor:
    cursor.execute(...)
```

**Benefício**: Garante fechamento automático de recursos.

#### 8.1.3. **Índices Estratégicos**

Índices criados em campos frequentemente consultados para otimizar queries analíticas.

#### 8.1.4. **QoS Configurado**

```python
channel.basic_qos(prefetch_count=1)
```

**Benefício**: Processa uma mensagem por vez, evitando sobrecarga e garantindo ordem.

#### 8.1.5. **Fila Durável**

```python
channel.queue_declare(queue=QUEUE_NAME, durable=True)
```

**Benefício**: Mensagens persistem mesmo em caso de reinicialização do broker.

### 8.2. Segurança e Gestão de Credenciais

O módulo segue boas práticas de segurança ao evitar o uso de credenciais hardcoded no código-fonte. Todas as informações sensíveis, como host, usuário e senha do RabbitMQ, são definidas por meio de variáveis de ambiente, carregadas em tempo de execução.

Essa abordagem reduz riscos de vazamento de credenciais, facilita a configuração por ambiente (desenvolvimento, homologação e produção) e está alinhada às recomendações de segurança para sistemas distribuídos e orientados a mensagens.

## 9. Evolução do Modelo de Dados e Camada de Validação

Com a maturação do projeto e o avanço da integração entre a linha de montagem e os sistemas analíticos, o modelo de dados do módulo IoT passou por uma evolução estrutural significativa. Essa nova versão do banco de dados foi projetada para **suportar validação de montagem**, **análise de consumo de peças (PRs)**, **gestão de estoque** e **visualizações analíticas avançadas**, mantendo compatibilidade com o fluxo de dados existente.

A Figura 2 apresenta a versão atualizada da arquitetura IoT do projeto, refletindo a evolução do sistema após a ampliação do modelo de dados e a inclusão da camada de validação de montagem e análise de consumo de peças (PR).

<div align="center">
  <small><strong style="font-size: 12px;">FIGURA 2 – Arquitetura IoT Atualizada</strong></small><br>
  <img src="../../assets/sprint3/arquitetura_atualizada.png" alt="Arquitetura IoT – versão atualizada" width="700"/><br>
  <small style="margin-top: 4px; font-size: 10px;">Fonte: Desenvolvido pelo grupo</small><br>
</div>

Essa atualização explicita a separação entre ingestão de eventos, persistência transacional, validação lógica e camada analítica, evidenciando como os dados coletados via RabbitMQ são processados, validados e transformados em informações operacionais e gerenciais.

### 9.1. Normalização Avançada e Entidades de Domínio

O novo esquema separa claramente **entidades mestres**, **eventos operacionais** e **resultados de validação**, seguindo princípios de modelagem analítica e transacional.

#### 9.1.1. Entidades Mestres

- **paises**: tabela de referência para normalização do país de produção.
- **veiculos**: entidade central que representa o veículo físico identificado pelo PIN.
- **dicionario_pr**: catálogo de códigos PR válidos.
- **dicionario_pr_valores**: dicionário expandido de valores por PR, família e modelo.
- **configuracao_esperada**: define a configuração correta de peças por modelo e categoria.

Essa separação elimina redundância, garante integridade semântica e permite evolução independente de regras de negócio.

### 9.2. Registro de Eventos e Produção

A rastreabilidade operacional é garantida por duas tabelas complementares:

- **eventos_montagem**: armazena cada evento recebido da linha, incluindo payload bruto em JSONB, permitindo auditoria completa.
- **veiculos_produzidos**: consolida o estado final do veículo após atingir estágios críticos (ex.: M313, G700).

Essa abordagem separa **evento** de **estado**, evitando sobrecarga analítica em tabelas transacionais.

### 9.3. Registro de Peças Instaladas e Validação de Montagem

O modelo passa a suportar validação explícita entre o que foi instalado e o que era esperado:

- **pecas_instaladas**: registra cada PR efetivamente identificado no veículo.
- **validacao_montagem**: armazena o resultado da comparação entre código esperado e recebido, classificando como:
  - `OK`
  - `ERRADO`
  - `AUSENTE`
  - `EXCEDENTE`

Essa tabela é o núcleo lógico que permite análises de qualidade, falhas recorrentes e impacto no estoque.

### 9.4. Regras de Validação Implementadas no Módulo Python

O módulo de processamento implementa regras de validação diretamente alinhadas ao modelo de dados:

- Validação geral por **modelo base**.
- Regra especial para **RAD**, validada pelo **modelo completo**.
- Tratamento explícito de:
  - peças ausentes,
  - peças erradas,
  - peças excedentes.

Os resultados são persistidos de forma transacional, garantindo consistência entre ingestão, validação e produção.

### 9.5. Camada Analítica: Views de Consumo e Risco

Para suportar dashboards e análises operacionais, foram criadas views materializáveis logicamente:

- **vw_consumo_diario_pr**: consumo real diário por código PR.
- **vw_consumo_media_movel_pr**: média móvel de 7 dias para suavização de tendência.
- **vw_mix_pr**: participação percentual de cada PR no mix diário.
- **vw_risco_estoque_pr**: cálculo de dias de cobertura com base em estoque planejado e demanda média.

Essas views desacoplam o processamento analítico das tabelas transacionais, garantindo performance e clareza semântica.

### 9.6. Impacto Arquitetural da Evolução

A evolução do banco de dados transforma o módulo IoT de um simples coletor de mensagens em um **sistema de validação e inteligência operacional**, capaz de:

- Identificar falhas de montagem em tempo quase real;
- Alimentar dashboards de qualidade e logística;
- Apoiar decisões de planejamento de estoque;
- Reduzir risco operacional e retrabalho na linha de produção.

Essa mudança mantém compatibilidade com o fluxo RabbitMQ → Python → PostgreSQL, ao mesmo tempo em que amplia significativamente o valor gerado pelos dados coletados.


## Referências

<br><a name="ref1">[1]:</a> CODD, E. F. A Relational Model of Data for Large Shared Data Banks. Communications of the ACM, New York, v. 13, n. 6, p. 377–387, jun. 1970.

<br><a name="ref2">[2]:</a> DATE, C. J. An Introduction to Database Systems. 8. ed. Boston: Addison-Wesley, 2004.

<br><a name="ref3">[3]:</a> ELMASRI, R.; NAVATHE, S. B. Fundamentos de Sistemas de Banco de Dados. 7. ed. São Paulo: Pearson, 2019.

<br><a name="ref4">[4]:</a> HOHPE, G.; WOOLF, B. Enterprise Integration Patterns: Designing, Building, and Deploying Messaging Solutions. Boston: Addison-Wesley, 2004.

<br><a name="ref5">[5]:</a> HUNT, A.; THOMAS, D. The Pragmatic Programmer: Your Journey to Mastery. 2. ed. Boston: Addison-Wesley, 2019.

<br><a name="ref6">[6]:</a> KLEPPMANN, M. Designing Data-Intensive Applications: The Big Ideas Behind Reliable, Scalable, and Maintainable Systems. Sebastopol: O'Reilly Media, 2017.

<br><a name="ref7">[7]:</a> MARTIN, R. C. Clean Code: A Handbook of Agile Software Craftsmanship. Boston: Prentice Hall, 2008.

<br><a name="ref8">[8]:</a> POSTGRESQL. PostgreSQL Documentation. Disponível em: https://www.postgresql.org/docs/
. Acesso em: 15 jan. 2025.

<br><a name="ref9">[9]:</a> PSYCOPG2. psycopg2 – PostgreSQL adapter for Python. Disponível em: https://www.psycopg.org/docs/
. Acesso em: 15 jan. 2025.

<br><a name="ref10">[10]:</a> PYTHON SOFTWARE FOUNDATION. Python Documentation. Disponível em: https://docs.python.org/3/
. Acesso em: 15 jan. 2025.

<br><a name="ref11">[11]:</a> RABBITMQ. RabbitMQ Documentation. Disponível em: https://www.rabbitmq.com/documentation.html
. Acesso em: 15 jan. 2025.

<br><a name="ref12">[12]:</a> RICHARDS, M.; FORD, N. Fundamentals of Software Architecture: An Engineering Approach. Sebastopol: O'Reilly Media, 2020.

<br><a name="ref13">[13]:</a> SILBERSCHATZ, A.; KORTH, H. F.; SUDARSHAN, S. Sistema de Banco de Dados. 6. ed. Rio de Janeiro: Elsevier, 2012.

<br><a name="ref14">[14]:</a> SUPABASE. Supabase Documentation. Disponível em: https://supabase.com/docs
. Acesso em: 15 jan. 2025.