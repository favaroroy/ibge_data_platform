from src.database import conectar_banco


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

    print("Tabela estados criada/verificada com sucesso.")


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

    print(f"{len(df)} estados carregados no PostgreSQL.")