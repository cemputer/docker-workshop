FROM python:3.13.11-slim

RUN pip install pandas pyarrow



COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/
WORKDIR /code
COPY pyproject.toml .python-version uv.lock ./
ENTRYPOINT ["uv", "run", "python", "pipeline.py"]

