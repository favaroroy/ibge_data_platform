SELECT COUNT(*) AS total_estados
FROM estados;

SELECT COUNT(*) AS total_municipios
FROM municipios;

SELECT
    m.id,
    m.nome AS municipio,
    e.sigla AS uf,
    e.nome AS estado
FROM municipios AS m
INNER JOIN estados AS e
    ON m.estado_id = e.id
ORDER BY e.sigla, m.nome;

SELECT
    e.sigla,
    e.nome AS estado,
    COUNT(m.id) AS quantidade_municipios
FROM estados AS e
LEFT JOIN municipios AS m
    ON m.estado_id = e.id
GROUP BY
    e.id,
    e.sigla,
    e.nome
ORDER BY quantidade_municipios DESC;