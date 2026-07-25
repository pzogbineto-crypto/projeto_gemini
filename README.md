# 🚀 Pipeline de Dados Financeiros End-to-End: API -> GCP -> dbt -> Prefect

Este projeto implementa uma arquitetura moderna de **ELT (Extract, Load, Transform)** automatizada na nuvem para captura, armazenamento e transformação de dados financeiros (cotações de moedas). 

O objetivo principal foi construir um ecossistema de dados resiliente, escalável e tipado utilizando as ferramentas mais demandadas pelo mercado atual de Engenharia de Dados.

---

**Problema que este projeto resolve**

Sistemas de dados precisam lidar com fontes externas, persistência incremental, modelagem analítica e automação de execução. Este projecto demonstra como estruturar esse fluxo de forma modular, com separação clara entre:

* extração de dados via API;
* armazenamento bruto em ficheiros JSON;
* carga para PostgreSQL no GCP;
* transformação com dbt;
* orquestração do pipeline com Prefect.

## 🏗️ Arquitetura do Projeto

O fluxo de dados segue o conceito de **Modern Data Stack** e foi estruturado da seguinte forma:

1. **Extração (Python):** Um script consome dados vivos de uma API financeira de cotações de moedas.
2. **Landing Zone (Local):** Os dados são salvos de forma incremental em arquivos JSON brutos.
3. **Carga (Cloud SQL / PostgreSQL):** Os dados brutos são injetados em uma instância gerenciada de PostgreSQL hospedada no Google Cloud Platform (GCP).
4. **Transformação (dbt - data build tool):** O dbt se conecta ao banco de dados na nuvem, realiza a limpeza, tipagem de dados (conversão de texto para numérico/timestamp) e materializa uma View analítica higienizada.
5. **Orquestração (Prefect):** O Prefect gerencia o fluxo de tarefas (DAG), lidando com dependências, controle de erros e agendamento via expressões CRON.

---

## 🛠️ Tecnologias e Ferramentas Utilizadas

* **Linguagem Principal:** Python 3.14+
* **Provedor de Nuvem:** Google Cloud Platform (GCP)
* **Banco de Dados:** Cloud SQL (PostgreSQL)
* **Engenharia Analítica:** dbt-core & dbt-postgres
* **Orquestração de Workflows:** Prefect (Python-first orchestrator)
* **Bibliotecas Python Adicionais:** Requests, Psycopg2-binary

---

## 📂 Estrutura do Repositório

* `ingestao.py`: Script responsável por consumir a API e gerar os artefatos JSON locais (Camada Raw).
* `carga_postgres.py`: Script responsável por ler o arquivo incremental mais recente e enviá-lo ao PostgreSQL no GCP.
* `meu_projeto_dbt/`: Diretório contendo a modelagem SQL do dbt, especificamente a pasta `models/staging/stg_cotacoes.sql` onde ocorre a transformação de tipos e a criação da View analítica.
* `orquestrador.py`: O cérebro do pipeline. Centraliza as tarefas sob a ótica do Prefect em forma de DAG e define o agendamento de execução.

---

## 🎯 Destaques Técnicos & Aprendizados

* **Design de Ingestão Incremental:** Implementação de lógica para processar apenas os arquivos mais recentes (*Delta Load*), economizando recursos computacionais e reduzindo custos de tráfego de rede.
* **Segurança e Redes na Nuvem:** Configuração de firewalls e regras de acesso de IPs autorizados para proteger a instância do Cloud SQL no GCP.
* **Separação de Camadas (Raw vs. Analytics):** O dado pousa no banco exatamente como veio da origem (em formato texto na camada pública) para garantir a integridade da ingestão. A inteligência de negócio e limpeza são totalmente isoladas na camada de *Analytics* via dbt.
* **Orquestração Moderna:** Substituição de cronjobs tradicionais pelo Prefect, permitindo monitoramento visual de falhas em tempo real e retentativas automáticas (*retries*) em caso de instabilidade de APIs.

---

## 🏃‍♂️ Como Executar este Projeto Localmente

### Pré-requisitos
* Python instalado;
* PostgreSQL activo localmente ou no GCP;
* credenciais e acesso configurados para a base de dados;
* ambiente dbt preparado com o profiles.yml.

### Passo a Passo
```bash
1. Clone o repositório:
git clone https://github.com/pedro-zogbi/projeto_gemini.git
cd cd projeto_gemini

2. Crie e ative o ambiente virtual:

python -m venv venv # Windows venv\Scripts\activate # macOS / Linux source venv/bin/activate

3. Instale as dependências:

pip install -r requirements.txt

4. Configure suas credenciais:
Insira os dados de conexão do seu banco de dados nos arquivos carga_postgres.py e configure o perfil do dbt no seu arquivo profiles.yml local.

Execute o orquestrador para rodar o pipeline completo:
python orquestrador.py

🧬 Desenvolvido por Pedro Zogbi Neto - Conecte-se comigo no LinkedIn https://www.linkedin.com/in/pedro-zogbi/
