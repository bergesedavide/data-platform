import os
from sqlalchemy import create_engine

def run_load(df, config):
    db_user = os.environ['POSTGRES_USER']
    db_password = os.environ['POSTGRES_PASSWORD']
    db_host = os.environ['POSTGRES_HOST']
    db_port = os.environ['POSTGRES_PORT']
    db_name = os.environ['POSTGRES_DB']

    engine = create_engine(f"postgresql://{db_user}:{db_password}@{db_host}:{db_port}/{db_name}")
    df.to_sql(config["target_table"], engine, if_exists="replace", index=False)