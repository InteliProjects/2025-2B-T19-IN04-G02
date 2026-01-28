CREATE VIEW vw_consumo_diario_pr AS
SELECT
    DATE(vm.criado_em) AS dia,
    vm.categoria AS codigo_pr,
    COUNT(*) AS consumo_real
FROM validacao_montagem vm
WHERE vm.status = 'OK'
GROUP BY 1, 2;

CREATE VIEW vw_consumo_media_movel_pr AS
SELECT
    dia,
    codigo_pr,
    consumo_real,
    AVG(consumo_real) OVER (
        PARTITION BY codigo_pr
        ORDER BY dia
        ROWS BETWEEN 6 PRECEDING AND CURRENT ROW
    ) AS media_movel_7d
FROM vw_consumo_diario_pr;

CREATE VIEW vw_mix_pr AS
SELECT
    dia,
    codigo_pr,
    consumo_real,
    ROUND(
        consumo_real * 100.0 /
        SUM(consumo_real) OVER (PARTITION BY dia),
        2
    ) AS percentual_mix
FROM vw_consumo_diario_pr;

CREATE VIEW vw_risco_estoque_pr AS
SELECT
    e.codigo_pr,
    e.modelo,
    e.estoque_total,
    e.demanda_media_diaria,
    ROUND(
        e.estoque_total / NULLIF(e.demanda_media_diaria, 0),
        1
    ) AS dias_de_cobertura
FROM estoque_planejado_pr e;
