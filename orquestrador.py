import os
import subprocess
from prefect import task, flow
# Importando as funções dos scripts que você já escreveu e testou!
from ingestao import extrair_e_salvar_dados
from carga_postgres import carregar_dados_no_postgres

@task(retries=3, retry_delay_seconds=60)
def tarefa_ingestao():
    print("--- [Prefect] Executando Ingestão da API ---")
    return extrair_e_salvar_dados()

@task
def tarefa_carga_postgres(dados_sucesso):
    if dados_sucesso:
        print("--- [Prefect] Executando Carga no PostgreSQL do GCP ---")
        carregar_dados_no_postgres()
    else:
        raise Exception("A ingestão falhou. Cancelando a carga no banco.")

@task
def tarefa_transformacao_dbt():
    print("--- [Prefect] Disparando as transformações no dbt ---")
    # Como o dbt está na pasta 'meu_projeto_dbt', precisamos avisar o script para rodar lá dentro
    caminho_dbt = os.path.join(os.getcwd(), "meu_projeto_dbt")
    
    # Executa o comando 'dbt run' direto no terminal de forma automatizada
# Executa o comando 'dbt run' direto no terminal de forma automatizada
    resultado = subprocess.run(["dbt", "run"], cwd=caminho_dbt, capture_output=True, text=True)
    
    print(resultado.stdout)
    if resultado.returncode != 0:
        print(resultado.stderr)
        raise Exception("O dbt falhou durante a transformação dos dados.")

# --- DESENHANDO A NOSSA DAG ---
@flow(name="Pipeline-Financeiro-Completo")
def pipeline_principal():
    # Passo 1: Extrai os dados da API
    dados = tarefa_ingestao()
    
    # Passo 2: Só carrega no banco se o Passo 1 devolver dados
    carga = tarefa_carga_postgres(dados)
    
    # Passo 3: Só transforma no dbt após o sucesso da carga
    tarefa_transformacao_dbt(wait_for=[carga])

if __name__ == "__main__":
    # Em vez de apenas rodar a função uma vez, vamos usar o .serve() do Prefect
    # Isso transforma o script em um "trabalhador" que fica ouvindo o relógio
    print("🚀 Iniciando o Orquestrador Prefect em modo Agendado...")
    
    pipeline_principal.serve(
        name="pipeline-financeiro-diario",
        # Opção 1: Usando Interval (Exemplo: a cada 60 minutos)
        # interval=3600 
        
        # Opção 2: Usando CRON (Mais profissional)
        # Esta expressão significa: "Rode todos os dias, de segunda a sexta, às 09:00 da manhã"
        cron="0 9 * * 1-5"
    )