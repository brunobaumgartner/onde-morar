PRAGMA foreign_keys = ON;

CREATE TABLE IF NOT EXISTS regiao_analitica (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    nome TEXT NOT NULL,
    tipo_regiao TEXT NOT NULL CHECK (tipo_regiao IN ('municipio', 'regiao_analitica', 'celula_mapa')),
    municipio TEXT NOT NULL,
    geometria TEXT NOT NULL,
    centro_latitude REAL NOT NULL,
    centro_longitude REAL NOT NULL,
    ativa INTEGER NOT NULL DEFAULT 1 CHECK (ativa IN (0, 1))
);

CREATE TABLE IF NOT EXISTS score_regiao (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    id_regiao INTEGER NOT NULL,
    score_seguranca REAL NOT NULL CHECK (score_seguranca BETWEEN 0 AND 100),
    score_transporte REAL NOT NULL CHECK (score_transporte BETWEEN 0 AND 100),
    score_preco REAL NOT NULL CHECK (score_preco BETWEEN 0 AND 100),
    score_comercio REAL NOT NULL CHECK (score_comercio BETWEEN 0 AND 100),
    score_saude REAL NOT NULL CHECK (score_saude BETWEEN 0 AND 100),
    score_final_base REAL NOT NULL CHECK (score_final_base BETWEEN 0 AND 100),
    data_referencia TEXT NOT NULL,
    FOREIGN KEY (id_regiao) REFERENCES regiao_analitica(id) ON DELETE CASCADE
);

CREATE TABLE IF NOT EXISTS app_config (
    id INTEGER PRIMARY KEY CHECK (id = 1),
    config_json TEXT NOT NULL,
    updated_at TEXT NOT NULL DEFAULT CURRENT_TIMESTAMP
);

CREATE INDEX IF NOT EXISTS idx_regiao_analitica_tipo ON regiao_analitica (tipo_regiao);
CREATE INDEX IF NOT EXISTS idx_regiao_analitica_municipio ON regiao_analitica (municipio);
CREATE INDEX IF NOT EXISTS idx_regiao_analitica_ativa ON regiao_analitica (ativa);
CREATE INDEX IF NOT EXISTS idx_score_regiao_id_regiao ON score_regiao (id_regiao);
CREATE INDEX IF NOT EXISTS idx_score_regiao_score_final_base ON score_regiao (score_final_base DESC);
