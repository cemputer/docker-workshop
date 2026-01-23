import pandas as pd
from sqlalchemy import create_engine

# 1. CSV'yi oku
df = pd.read_csv('taxi_zone_lookup.csv')

# 2. Bağlantı motorunu oluştur (Senin WSL -> Docker bağlantın için localhost)
engine = create_engine('postgresql://root:root@localhost:5432/ny_taxi')

# 3. Veriyi 'zones' adıyla tabloya bas
df.to_sql(name='zones', con=engine, if_exists='replace', index=False)

print("Zones tablosu başarıyla yüklendi!")