PRAGMA foreign_keys = OFF;
DELETE FROM score_regiao;
DELETE FROM regiao_analitica;
DELETE FROM app_config;
DELETE FROM sqlite_sequence WHERE name IN ('regiao_analitica', 'score_regiao');
PRAGMA foreign_keys = ON;

INSERT INTO regiao_analitica (nome, tipo_regiao, municipio, geometria, centro_latitude, centro_longitude, ativa) VALUES
    ('Belford Roxo', 'municipio', 'Belford Roxo', '{"type":"Polygon","coordinates":[[[-43.4600,-22.6900],[-43.3300,-22.6900],[-43.3300,-22.8100],[-43.4600,-22.8100],[-43.4600,-22.6900]]]}', -22.7500, -43.3950, 1),
    ('Duque de Caxias', 'municipio', 'Duque de Caxias', '{"type":"Polygon","coordinates":[[[-43.3800,-22.6300],[-43.1100,-22.6300],[-43.1100,-22.8300],[-43.3800,-22.8300],[-43.3800,-22.6300]]]}', -22.7300, -43.2450, 1),
    ('Nova Iguacu', 'municipio', 'Nova Iguacu', '{"type":"Polygon","coordinates":[[[-43.5600,-22.7100],[-43.3100,-22.7100],[-43.3100,-22.9100],[-43.5600,-22.9100],[-43.5600,-22.7100]]]}', -22.8100, -43.4350, 1),
    ('Rio de Janeiro', 'municipio', 'Rio de Janeiro', '{"type":"Polygon","coordinates":[[[-43.8000,-22.7300],[-43.1000,-22.7300],[-43.1000,-23.0800],[-43.8000,-23.0800],[-43.8000,-22.7300]]]}', -22.9050, -43.4500, 1),
    ('Sao Goncalo', 'municipio', 'Sao Goncalo', '{"type":"Polygon","coordinates":[[[-43.1500,-22.7400],[-42.9200,-22.7400],[-42.9200,-22.9300],[-43.1500,-22.9300],[-43.1500,-22.7400]]]}', -22.8350, -43.0350, 1),

    ('Belford Roxo Norte', 'regiao_analitica', 'Belford Roxo', '{"type":"Polygon","coordinates":[[[-43.4550,-22.6950],[-43.3900,-22.6950],[-43.3900,-22.7550],[-43.4550,-22.7550],[-43.4550,-22.6950]]]}', -22.7250, -43.4225, 1),
    ('Belford Roxo Sul', 'regiao_analitica', 'Belford Roxo', '{"type":"Polygon","coordinates":[[[-43.3900,-22.7500],[-43.3350,-22.7500],[-43.3350,-22.8050],[-43.3900,-22.8050],[-43.3900,-22.7500]]]}', -22.7775, -43.3625, 1),
    ('Duque Centro', 'regiao_analitica', 'Duque de Caxias', '{"type":"Polygon","coordinates":[[[-43.3200,-22.7200],[-43.2400,-22.7200],[-43.2400,-22.7850],[-43.3200,-22.7850],[-43.3200,-22.7200]]]}', -22.7525, -43.2800, 1),
    ('Duque Baixada Norte', 'regiao_analitica', 'Duque de Caxias', '{"type":"Polygon","coordinates":[[[-43.2450,-22.6600],[-43.1600,-22.6600],[-43.1600,-22.7350],[-43.2450,-22.7350],[-43.2450,-22.6600]]]}', -22.6975, -43.2025, 1),
    ('Nova Iguacu Centro', 'regiao_analitica', 'Nova Iguacu', '{"type":"Polygon","coordinates":[[[-43.5000,-22.7600],[-43.4200,-22.7600],[-43.4200,-22.8300],[-43.5000,-22.8300],[-43.5000,-22.7600]]]}', -22.7950, -43.4600, 1),
    ('Nova Iguacu Oeste', 'regiao_analitica', 'Nova Iguacu', '{"type":"Polygon","coordinates":[[[-43.5550,-22.8000],[-43.4750,-22.8000],[-43.4750,-22.8900],[-43.5550,-22.8900],[-43.5550,-22.8000]]]}', -22.8450, -43.5150, 1),
    ('Rio Zona Sul', 'regiao_analitica', 'Rio de Janeiro', '{"type":"Polygon","coordinates":[[[-43.2500,-22.9100],[-43.1600,-22.9100],[-43.1600,-23.0200],[-43.2500,-23.0200],[-43.2500,-22.9100]]]}', -22.9650, -43.2050, 1),
    ('Rio Grande Tijuca', 'regiao_analitica', 'Rio de Janeiro', '{"type":"Polygon","coordinates":[[[-43.3300,-22.8700],[-43.2300,-22.8700],[-43.2300,-22.9500],[-43.3300,-22.9500],[-43.3300,-22.8700]]]}', -22.9100, -43.2800, 1),
    ('Rio Barra e Jacarepagua', 'regiao_analitica', 'Rio de Janeiro', '{"type":"Polygon","coordinates":[[[-43.5200,-22.8800],[-43.3200,-22.8800],[-43.3200,-23.0400],[-43.5200,-23.0400],[-43.5200,-22.8800]]]}', -22.9600, -43.4200, 1),
    ('Sao Goncalo Centro', 'regiao_analitica', 'Sao Goncalo', '{"type":"Polygon","coordinates":[[[-43.0900,-22.8000],[-43.0100,-22.8000],[-43.0100,-22.8800],[-43.0900,-22.8800],[-43.0900,-22.8000]]]}', -22.8400, -43.0500, 1),
    ('Sao Goncalo Leste', 'regiao_analitica', 'Sao Goncalo', '{"type":"Polygon","coordinates":[[[-43.0100,-22.7900],[-42.9300,-22.7900],[-42.9300,-22.8750],[-43.0100,-22.8750],[-43.0100,-22.7900]]]}', -22.8325, -42.9700, 1),

    ('Celula Rio Centro-Sul', 'celula_mapa', 'Rio de Janeiro', '{"type":"Polygon","coordinates":[[[-43.2800,-22.9000],[-43.1800,-22.9000],[-43.1800,-23.0000],[-43.2800,-23.0000],[-43.2800,-22.9000]]]}', -22.9500, -43.2300, 1),
    ('Celula Rio Oeste', 'celula_mapa', 'Rio de Janeiro', '{"type":"Polygon","coordinates":[[[-43.6000,-22.8500],[-43.4300,-22.8500],[-43.4300,-23.0200],[-43.6000,-23.0200],[-43.6000,-22.8500]]]}', -22.9350, -43.5150, 1),
    ('Celula Baixada Oeste', 'celula_mapa', 'Nova Iguacu', '{"type":"Polygon","coordinates":[[[-43.5600,-22.7600],[-43.3900,-22.7600],[-43.3900,-22.9000],[-43.5600,-22.9000],[-43.5600,-22.7600]]]}', -22.8300, -43.4750, 1),
    ('Celula Baixada Leste', 'celula_mapa', 'Duque de Caxias', '{"type":"Polygon","coordinates":[[[-43.3900,-22.6500],[-43.1800,-22.6500],[-43.1800,-22.8200],[-43.3900,-22.8200],[-43.3900,-22.6500]]]}', -22.7350, -43.2850, 1),
    ('Celula Leste Metropolitano', 'celula_mapa', 'Sao Goncalo', '{"type":"Polygon","coordinates":[[[-43.1500,-22.7600],[-42.9300,-22.7600],[-42.9300,-22.9200],[-43.1500,-22.9200],[-43.1500,-22.7600]]]}', -22.8400, -43.0400, 1);

INSERT INTO score_regiao (id_regiao, score_seguranca, score_transporte, score_preco, score_comercio, score_saude, score_final_base, data_referencia) VALUES
    (1, 45, 58, 86, 54, 60, 60.60, '2026-01-01'),
    (2, 52, 70, 78, 66, 72, 67.60, '2026-01-01'),
    (3, 50, 62, 84, 64, 65, 65.00, '2026-01-01'),
    (4, 70, 88, 48, 92, 90, 77.60, '2026-01-01'),
    (5, 58, 64, 82, 62, 70, 67.20, '2026-01-01'),
    (6, 42, 54, 88, 50, 56, 58.00, '2026-01-01'),
    (7, 48, 61, 84, 58, 63, 62.80, '2026-01-01'),
    (8, 55, 78, 76, 70, 78, 71.40, '2026-01-01'),
    (9, 50, 63, 82, 60, 69, 64.80, '2026-01-01'),
    (10, 57, 72, 80, 72, 74, 71.00, '2026-01-01'),
    (11, 46, 56, 90, 55, 61, 61.60, '2026-01-01'),
    (12, 78, 92, 42, 96, 93, 80.20, '2026-01-01'),
    (13, 62, 89, 66, 85, 86, 77.60, '2026-01-01'),
    (14, 76, 74, 58, 82, 82, 74.40, '2026-01-01'),
    (15, 60, 70, 78, 68, 76, 70.40, '2026-01-01'),
    (16, 56, 58, 86, 59, 66, 65.00, '2026-01-01'),
    (17, 70, 88, 50, 92, 90, 78.00, '2026-01-01'),
    (18, 72, 68, 64, 78, 76, 71.60, '2026-01-01'),
    (19, 52, 64, 84, 62, 68, 66.00, '2026-01-01'),
    (20, 50, 68, 82, 64, 70, 66.80, '2026-01-01'),
    (21, 58, 66, 80, 64, 72, 68.00, '2026-01-01');

INSERT INTO app_config (id, config_json, updated_at) VALUES (
    1,
    '{"nome_projeto":"Onde Morar","estado":"RJ","municipios":"Belford Roxo, Duque de Caxias, Nova Iguacu, Rio de Janeiro, Sao Goncalo","fonte_dados":"mock","pesos":{"peso_seg":1,"peso_transp":1,"peso_preco":1,"peso_comercio":1,"peso_saude":1},"mapa":{"centro_lat":-22.86,"centro_lng":-43.28,"zoom":9}}',
    CURRENT_TIMESTAMP
)
ON CONFLICT(id) DO UPDATE SET
    config_json = excluded.config_json,
    updated_at = CURRENT_TIMESTAMP;
