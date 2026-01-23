import pandas as pd
import click
from sqlalchemy import create_engine

@click.command()
@click.option('--pg_user', default='root', help='PostgreSQL user')
@click.option('--pg_pass', default='root', help='PostgreSQL password')
@click.option('--pg_host', default='localhost', help='PostgreSQL host')
@click.option('--pg_port', default=5432, type=int, help='PostgreSQL port')
@click.option('--pg_db', default='ny_taxi', help='PostgreSQL database name')
def data_ingest(pg_user, pg_pass, pg_host, pg_port, pg_db):
        
    df_trip = pd.read_parquet("./data_file/green_tripdata_2025-11.parquet")
    df_zone = pd.read_csv("./data_file/taxi_zone_lookup.csv")

    con_str = f"postgresql://{pg_user}:{pg_pass}@{pg_host}:{pg_port}/{pg_db}"

    engine = create_engine(con_str)

    df_trip.to_sql(name="DB_TRIP", con=engine, if_exists="replace")
    df_zone.to_sql(name="DB_ZONE", con=engine, if_exists="replace")

    print("db was created succesfully.")

if __name__ == '__main__':
    data_ingest()