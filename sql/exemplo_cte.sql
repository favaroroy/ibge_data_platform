-- Pergunta:
-- Quais estados possuem uma quantidade de municípios acima da média nacional?
-- Usando a terminologia CTE:
-- o fluxo dessa querry segue maisoumenos assim:
-- cte(conta municípios de cada estado) -> AVG(média dessas contagens) -> Consulta Principal(conta novamente municípios por estado) -> Having(quantidade > média)

WITH municipio_por_estado AS (
    SELECT
        estado_id,
        COUNT(*) AS quantidade
    FROM municipios
    GROUP BY estado_id
)

SELECT
    e.nome,
    COUNT(m.id) AS quantidade_municipios
FROM estados AS e
LEFT JOIN municipios AS m
    ON m.estado_id = e.id
GROUP BY e.id, e.nome
HAVING COUNT(m.id) > (
    SELECT AVG(quantidade)
    FROM municipio_por_estado
);