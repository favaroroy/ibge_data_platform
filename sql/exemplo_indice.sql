SELECT *
FROM municipios
WHERE estado_id = 35
LIMIT 10;

CREATE INDEX IF NOT EXISTS idx_municipios_estado_id
ON municipios(estado_id);   

SELECT
    indexname,
    indexdef
FROM pg_indexes
WHERE tablename = 'municipios';