import logging

from src.database import conectar_banco


logger = logging.getLogger(__name__)


def criar_tabela_estados():

    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS estados (
            id INTEGER PRIMARY KEY,
            sigla VARCHAR(2) NOT NULL,
            nome VARCHAR(100) NOT NULL
        );
        """
    )

    conexao.commit()

    cursor.close()
    conexao.close()

    logger.info("Tabela estados criada/verificada com sucesso.")


def criar_tabela_municipios():

    conexao = conectar_banco()
    cursor = conexao.cursor()

    cursor.execute(
        """
        CREATE TABLE IF NOT EXISTS municipios (
            id INTEGER PRIMARY KEY,
            nome VARCHAR(150) NOT NULL,
            estado_id INTEGER NOT NULL,

            CONSTRAINT fk_municipios_estados
                FOREIGN KEY (estado_id)
                REFERENCES estados(id)
        );
        """
    )

    conexao.commit()

    cursor.close()
    conexao.close()

    logger.info("Tabela municipios criada/verificada com sucesso.")


def carregar_estados(df):

    conexao = conectar_banco()
    cursor = conexao.cursor()

    for _, estado in df.iterrows():

        cursor.execute(
            """
            INSERT INTO estados (
                id,
                sigla,
                nome
            )
            VALUES (%s, %s, %s)

            ON CONFLICT (id)
            DO UPDATE SET
                sigla = EXCLUDED.sigla,
                nome = EXCLUDED.nome;
            """,
            (
                int(estado["id"]),
                estado["sigla"],
                estado["nome"]
            )
        )

    conexao.commit()

    cursor.close()
    conexao.close()

    logger.info(f"{len(df)} estados carregados no PostgreSQL.")


def carregar_municipios(df):

    conexao = conectar_banco()
    cursor = conexao.cursor()

    dados = [
        (
            int(linha["id"]),
            linha["nome"],
            int(linha["estado_id"])
        )
        for _, linha in df.iterrows()
    ]

    cursor.executemany(
        """
        INSERT INTO municipios (
            id,
            nome,
            estado_id
        )
        VALUES (%s, %s, %s)

        ON CONFLICT (id)
        DO UPDATE SET
            nome = EXCLUDED.nome,
            estado_id = EXCLUDED.estado_id;
        """,
        dados
    )

    conexao.commit()

    cursor.close()
    conexao.close()

    logger.info(f"{len(df)} municípios carregados no PostgreSQL.")