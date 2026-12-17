CREATE OR REPLACE VIEW vw_municipios_estados AS 
SELECT
    m.nome AS municipio,
    e.sigla AS uf,
    e.nome AS estado
FROM municipios AS m
INNER JOIN estados AS e
    ON m.estado_id = e.id;

SELECT *
FROM vw_municipios_estados
WHERE uf = 'SP'
ORDER BY municipio
LIMIT 10;