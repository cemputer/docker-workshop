# 1. Base Image: Python 3.9 kurulu Linux
FROM python:3.9-slim

# 2. Dependencies: Pandas ve Pyarrow'u image içine kur
RUN pip install pandas pyarrow

# 3. Work Directory: Container içinde /app klasörüne geç
WORKDIR /app

# 4. Copy: Host'taki scripti image içine kopyala
COPY ingest_data.py ./

# 5. Entrypoint: Container çalıştığında bu komutu baz al
# Burası KRİTİK. Docker run komutundan gelen argümanlar bu komutun sonuna eklenir.
ENTRYPOINT ["python", "ingest_data.py"]