### Nesse projeto na etapa de **Extract** eu coleto dados de clientes e de produtos de uma API chamada https://fakestoreapi.com usando a biblioteca requests, Pandas e duas funções de extração.

## def extract_product():
Extrai os dados correspodentes aos produtos dessa API verifica se a resposta do servidor foi positiva(200) e trata possíveis falhas como 

*requests.exceptions.Timeout* ocorre quando a API demora responder.

*requests.exceptions.ConnectionError* ocorre quando há uma falha de DNS, sem internet, host recusou conexão ou API fora do ar.

*requests.exceptions.HTTPError* ocorre quando acontece um erro na requisição do URL.

## def extract_users():
Extrai os dados correspodentes aos usuários dessa API
e faz as mesmas verificações e tratamento de erros que a primeira função.

### Na etapa de **Transform** eu renomeio algumas colunas que vieram do resultado da API e crio novas colunas a partir das colunas já existentes para dividir melhor as informações usando duas funções.

## def transform_product(product_df):

Aplica tudo dito anteriormente somente na tabela relacionada aos produtos, e também faz uma mudança no tipo coluna 'product_price' garatindo que ela seja *float*.

## def transform_user(user_df):

Realiza as mesmas ações de transform_product sem contar com a validação, e cria novas colunas a partir de colunas já criadas como 'first_name' e 'last_name' que estavam inclusas na linha da coluna 'name' e retorna essa tabela tratada para o banco do Postgres, assim como no transform_product.

### A última etapa **Load** consiste em pegar as tabelas 'product_df' e 'user_df' e fazer a conexão dessas duas tabelas usando o SQLAlchemy para o servidor local do Postgres usando a função load_to_postgres(df, table_name):.

### O arquivo main.py serve para juntar todos esses arquivos para serem executados usando a função run_pipeline():.