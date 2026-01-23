# Start Point
FROM python:3.13.10-slim

# uv Package
COPY --from=ghcr.io/astral-sh/uv:latest /uv /bin/

# Work directory. This row created //app dir in the docker container.
WORKDIR /code

# Add virtual env. to PATH so we can use installed packages
ENV PATH="/code/.venv/bin:$PATH"

#Copy local to docker path
COPY "pyproject.toml" "uv.lock" ".python-version" ./

#Install dependences from uv.lock
RUN uv sync --locked

#TEMP
COPY data_ingest.py .

COPY data_file ./data_file

#When the Container run this command first work (entrypoint logic.)
ENTRYPOINT [ "uv", "run", "python", "data_ingest.py"]