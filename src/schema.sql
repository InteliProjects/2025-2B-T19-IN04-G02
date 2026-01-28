CREATE TABLE IF NOT EXISTS paises (
    codigo TEXT PRIMARY KEY,
    nome TEXT NOT NULL
);

CREATE TABLE IF NOT EXISTS veiculos (
    pin TEXT PRIMARY KEY,
    model TEXT NOT NULL,
    modelo_descricao TEXT,
    ano_modelo TEXT,
    ano_producao TEXT,
    cor TEXT,
    pais_codigo TEXT REFERENCES paises(codigo),
    spj TEXT,
    criado_em TIMESTAMP DEFAULT now()
);

CREATE TABLE IF NOT EXISTS eventos_montagem (
    id BIGSERIAL PRIMARY KEY,
    pin TEXT REFERENCES veiculos(pin),
    stage TEXT,
    stage_timestamp TIMESTAMP,
    recebido_em TIMESTAMP DEFAULT now(),
    payload JSONB
);

CREATE TABLE IF NOT EXISTS veiculos_produzidos (
    id BIGSERIAL PRIMARY KEY,
    pin TEXT REFERENCES veiculos(pin),
    data_producao TIMESTAMP,
    stage_final TEXT,
    status TEXT DEFAULT 'PRODUZIDO',
    criado_em TIMESTAMP DEFAULT now()
);

CREATE TABLE IF NOT EXISTS dicionario_pr (
    codigo TEXT PRIMARY KEY,
    categoria TEXT NOT NULL,
    descricao TEXT
);

CREATE TABLE IF NOT EXISTS dicionario_pr_valores (
    id BIGSERIAL PRIMARY KEY,
    codigo TEXT NOT NULL,
    valor TEXT,
    familia TEXT,
    modelo TEXT,
    descricao TEXT
);

CREATE UNIQUE INDEX IF NOT EXISTS uq_dicionario_pr_valores_codigo_valor_familia_modelo
ON dicionario_pr_valores(codigo, valor, familia, modelo);

CREATE TABLE IF NOT EXISTS pecas_instaladas (
    id BIGSERIAL PRIMARY KEY,
    pin TEXT REFERENCES veiculos(pin),
    codigo_pr TEXT REFERENCES dicionario_pr(codigo),
    valor TEXT,
    instalado_em TIMESTAMP DEFAULT now()
);

CREATE TABLE IF NOT EXISTS configuracao_esperada (
    id BIGSERIAL PRIMARY KEY,
    model TEXT NOT NULL,
    categoria TEXT NOT NULL,
    codigo_pr_esperado TEXT,
    UNIQUE (model, categoria, codigo_pr_esperado)
);

CREATE TABLE IF NOT EXISTS validacao_montagem (
    id BIGSERIAL PRIMARY KEY,
    pin TEXT REFERENCES veiculos(pin),
    categoria TEXT,
    codigo_esperado TEXT,
    codigo_recebido TEXT,
    status TEXT,
    criado_em TIMESTAMP DEFAULT now()
);

CREATE TABLE estoque_planejado_pr (
    codigo_pr TEXT,
    modelo TEXT,
    estoque_total INT,
    demanda_media_diaria INT
);


CREATE INDEX IF NOT EXISTS idx_veiculos_model ON veiculos(model);
CREATE INDEX IF NOT EXISTS idx_veiculos_pais ON veiculos(pais_codigo);
CREATE INDEX IF NOT EXISTS idx_veiculos_criado_em ON veiculos(criado_em);

CREATE INDEX IF NOT EXISTS idx_eventos_pin ON eventos_montagem(pin);
CREATE INDEX IF NOT EXISTS idx_eventos_stage ON eventos_montagem(stage);
CREATE INDEX IF NOT EXISTS idx_eventos_timestamp ON eventos_montagem(stage_timestamp);

CREATE INDEX IF NOT EXISTS idx_pr_pin ON pecas_instaladas(pin);
CREATE INDEX IF NOT EXISTS idx_pr_codigo ON pecas_instaladas(codigo_pr);
CREATE INDEX IF NOT EXISTS idx_pr_valor ON pecas_instaladas(valor);

CREATE INDEX IF NOT EXISTS idx_cfg_model ON configuracao_esperada(model);
CREATE INDEX IF NOT EXISTS idx_cfg_categoria ON configuracao_esperada(categoria);

CREATE INDEX IF NOT EXISTS idx_val_pin ON validacao_montagem(pin);
CREATE INDEX IF NOT EXISTS idx_val_status ON validacao_montagem(status);

ALTER TABLE veiculos_produzidos
ADD CONSTRAINT uq_veiculos_produzidos_pin UNIQUE(pin);
