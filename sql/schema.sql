CREATE TABLE IF NOT EXISTS estados (
    id INTEGER PRIMARY KEY,
    sigla VARCHAR(2) NOT NULL,
    nome VARCHAR(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS municipios (
    id INTEGER PRIMARY KEY,
    nome VARCHAR(150) NOT NULL,
    estado_id INTEGER NOT NULL,

    CONSTRAINT fk_municipios_estados
        FOREIGN KEY (estado_id)
        REFERENCES estados(id)
);