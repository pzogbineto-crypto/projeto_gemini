{{ config(materialized='view') }}

WITH fonte_dados AS (
    SELECT * FROM public.fato_cotacoes_raw
)

SELECT
    id,
    moeda,
    nome_moeda,
    CAST(valor_compra AS NUMERIC) AS valor_compra,
    CAST(valor_venda AS NUMERIC) AS valor_venda,
    CAST(data_atualizacao AS TIMESTAMP) AS data_atualizacao,
    data_ingestao
FROM fonte_dados