from sqlalchemy import create_engine
import pandas as pd
import click

# CSV dosyasındaki kolonların tiplerini belirliyor.
# Bu sayede Pandas dosyayı okurken doğru veri tiplerini kullanıyor.
dtype = {
    "VendorID": "Int64",
    "passenger_count": "Int64",
    "trip_distance": "float64",
    "RatecodeID": "Int64",
    "store_and_fwd_flag": "string",
    "PULocationID": "Int64",
    "DOLocationID": "Int64",
    "payment_type": "Int64",
    "fare_amount": "float64",
    "extra": "float64",
    "mta_tax": "float64",
    "tip_amount": "float64",
    "tolls_amount": "float64",
    "improvement_surcharge": "float64",
    "total_amount": "float64",
    "congestion_surcharge": "float64"
}
parse_dates = [
    "tpep_pickup_datetime",
    "tpep_dropoff_datetime"
]

@click.command()
@click.option('--user', default='root', help='PostgreSQL user')
@click.option('--passw', default='root', help='PostgreSQL password')
@click.option('--host', default='localhost', help='PostgreSQL host')
@click.option('--port', default='5432', help='PostgreSQL port')
@click.option('--db', default='ny_taxi', help='PostgreSQL database name')
@click.option('--target_table', default='yellow_taxi_data', help='Target table name')
@click.option('--year', default=2021, type=int, help='Year of data')
@click.option('--month', default=1, type=int, help='Month of data')
@click.option('--chunk_size', default=100000, type=int, help='Chunk size for reading CSV')


def run(user, passw, host, port, db, target_table, year, month, chunk_size):
    """Ingest NYC taxi data into PostgreSQL database."""

    prefix = 'https://github.com/DataTalksClub/nyc-tlc-data/releases/download/yellow/'
    file_name = f'yellow_tripdata_{year}-{month:02d}.csv.gz'
    url = prefix + file_name
    df_iter = pd.read_csv(
        url,
        dtype=dtype,
        parse_dates=parse_dates,
        iterator=True,
        chunksize=chunk_size
    )

    #SQLAlchemy, Python kodunu alır, SQL sorgusuna çevirir ve veritabanına gönderir. Burada create_engine ile bağlantı oluşturuluyor.
    engine = create_engine('postgresql://{}:{}@{}:{}/{}'.format(user, passw, host, port, db))

    first = True
    for df_chunk in df_iter:
        if first:
            # Create table schema (no data)
            df_chunk.head(0).to_sql(
                name=target_table,
                con=engine,
                if_exists="replace"
            )
            first = False
            print("Table created")

        # Insert chunk
        df_chunk.to_sql(
            name=target_table,
            con=engine,
            if_exists="append"
        )

        print("Inserted:", len(df_chunk))


if __name__ == '__main__':
    run()