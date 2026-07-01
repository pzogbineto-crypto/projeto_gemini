import psycopg2
import json
import os
from datetime import datetime

# --- CONFIGURAÇÕES DE CONEXÃO (Substitua com os seus dados) ---
DB_HOST = "34.66.226.22"
DB_NAME = "postgres"  # Banco padrão que o GCP cria
DB_USER = "postgres"  # Usuário padrão que o GCP cria
DB_PASS = "Ped13Giu27#@"
DB_PORT = "5432"      # Porta padrão do Postgres

def carregar_dados_no_postgres():
    # 1. Buscar o arquivo JSON mais recente na nossa pasta 'dados_brutos'
    pasta = "dados_brutos"
    arquivos = [os.path.join(pasta, f) for f in os.listdir(pasta) if f.endswith('.json')]
    
    if not arquivos:
        print("Nenhum arquivo JSON encontrado para carregar.")
        return
    
    # Pega o arquivo mais recente baseado na data de modificação
    arquivo_recente = max(arquivos, key=os.path.getmtime)
    print(f"Lendo o arquivo mais recente: {arquivo_recente}")
    
    with open(arquivo_recente, "r", encoding="utf-8") as f:
        dados_combustivel = json.load(f)
    
    # 2. Conectar ao Banco de Dados no GCP
    try:
        print(f"[{datetime.now()}] Conectando ao Cloud SQL no GCP...")
        conexao = psycopg2.connect(
            host=DB_HOST,
            database=DB_NAME,
            user=DB_USER,
            password=DB_PASS,
            port=DB_PORT
        )
        cursor = conexao.cursor()
        print("Conexão estabelecida com sucesso!")
        
        # 3. Criar a tabela Raw (Bruta) se ela não existir
        # Note que guardamos quase tudo como TEXT ou VARCHAR porque na camada RAW não alteramos o tipo do dado original da API
        query_criar_tabela = """
        CREATE TABLE IF NOT EXISTS fato_cotacoes_raw (
            id SERIAL PRIMARY KEY,
            moeda VARCHAR(10),
            nome_moeda TEXT,
            valor_compra VARCHAR(20),
            valor_venda VARCHAR(20),
            data_atualizacao TEXT,
            data_ingestao TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        );
        """
        cursor.execute(query_criar_tabela)
        conexao.commit()
        print("Tabela 'fato_cotacoes_raw' verificada/criada.")
        
        # 4. Inserir os dados no banco
        query_insercao = """
        INSERT INTO fato_cotacoes_raw (moeda, nome_moeda, valor_compra, valor_venda, data_atualizacao)
        VALUES (%s, %s, %s, %s, %s);
        """
        
        valores = (
            dados_combustivel.get("code"),
            dados_combustivel.get("name"),
            dados_combustivel.get("bid"),
            dados_combustivel.get("ask"),
            dados_combustivel.get("create_date")
        )
        
        cursor.execute(query_insercao, valores)
        conexao.commit()
        print("Dados inseridos com sucesso no PostgreSQL do GCP!")
        
        # Fechar conexões
        cursor.close()
        conexao.close()
        
    except Exception as e:
        print(f"Falha crítica na conexão ou carga do banco: {e}")

if __name__ == "__main__":
    carregar_dados_no_postgres()