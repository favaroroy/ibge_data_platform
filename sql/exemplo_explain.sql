-- EXPLAIN mostra o plano que o PostgreSQL pretende usar para executar a query.
EXPLAIN
SELECT *
FROM municipios
WHERE estado_id = 35;

-- EXPLAIN ANALYZE executa a query de verdade e mostra como ela foi executada, com dados reais de
EXPLAIN ANALYZE
SELECT *
FROM municipios
WHERE estado_id = 35;