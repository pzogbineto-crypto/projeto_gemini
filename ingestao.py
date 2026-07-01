import requests
import json
from datetime import datetime
import os

URL = "https://economia.awesomeapi.com.br/last/USD-BRL"

def extrair_e_salvar_dados():
    print(f"[{datetime.now()}] Iniciando a extração de dados financeiros...")
    
    try:
        resposta = requests.get(URL)
        
        if resposta.status_code == 200:
            dados = resposta.json()
            info_dolar = dados["USDBRL"]
            
            # --- NOVA PARTE: SALVANDO O ARQUIVO BRUTO ---
            # Criamos uma pasta chamada 'dados_brutos' se ela não existir
            os.makedirs("dados_brutos", exist_ok=True)
            
            # Geramos um timestamp para o nome do arquivo (Ex: cotacao_20260701_090500.json)
            timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
            nome_arquivo = f"dados_brutos/cotacao_{timestamp}.json"
            
            # Salvando o JSON fisicamente na pasta
            with open(nome_arquivo, "w", encoding="utf-8") as f:
                json.dump(info_dolar, f, ensure_ascii=False, indent=4)
                
            print(f"Sucesso! Dados salvos localmente em: {nome_arquivo}")
            return info_dolar
        else:
            print(f"Erro na API. Status Code: {resposta.status_code}")
            return None
            
    except Exception as e:
        print(f"Ocorreu um erro inesperado: {e}")
        return None

if __name__ == "__main__":
    extrair_e_salvar_dados()