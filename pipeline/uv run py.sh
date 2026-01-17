docker run -it --rm taxi_ingest:v001   --user=root   --passw=root   --host=localhost   --port=5432   
--db=ny_                                                                              
taxi   --target_table=yellow_taxi_trips_2021_1 --year=2021 --month=1 --chunk_size=100000