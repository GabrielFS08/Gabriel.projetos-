from sqlalchemy import create_engine


host = "***.**.***.*"
port = 5432
user = "postgres"
password = "sua_senha"
db_name = "fake_store_db"

def load_to_postgres(df, table_name):
    engine = create_engine(f"postgresql://{user}:{password}@{host}:{port}/{db_name}")

    df.to_sql(table_name,
              engine,
              if_exists = "replace",
              index = False)

    print("Data loaded to postgres succesfully")