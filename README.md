# Pipeline ETL para Dados de Clientes

Este projeto implementa um pipeline simples de Extração, Transformação e Carga (ETL) para processar dados de clientes de um arquivo CSV. Ele categoriza os clientes como "Leais" ou "Novos" com base na data de assinatura e gera mensagens de marketing personalizadas.

## Funcionalidades

- **Extração**: Carrega dados de clientes de um arquivo CSV.
- **Transformação**: Converte datas de assinatura, categoriza clientes e cria mensagens de marketing.
- **Carga**: Salva os dados processados em um novo arquivo CSV.

## Requisitos

- Python 3.x
- pandas

Instale as dependências com:
```
pip install -r requirements.txt
```

## Uso

1. Coloque o arquivo CSV de entrada no diretório `data/` (ex.: `customers-10000.csv`).
2. Execute o pipeline:
   ```
   python etl_pipeline.py
   ```
3. A saída será salva no diretório `output/` como `customers_marketing.csv`.

## Formato dos Dados

O CSV de entrada deve conter colunas como:
- First Name
- Company
- Subscription Date (em um formato de data analisável)
