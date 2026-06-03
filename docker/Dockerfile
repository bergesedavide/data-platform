FROM python:3.11-slim

# Evita problemi output/log
ENV PYTHONUNBUFFERED=1

# Directory di lavoro
WORKDIR /app

# Installa dipendenze di sistema base (utile per psycopg2, pandas, ecc.)
RUN apt-get update && apt-get install -y \
    build-essential \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Copia requirements / pyproject prima (cache Docker migliore)
COPY pyproject.toml /app/

# Se usi pip standard (non poetry)
RUN pip install --upgrade pip

# Copia tutto il progetto
COPY . /app

# IMPORTANTISSIMO: aggiungi src al PYTHONPATH
ENV PYTHONPATH=/app/src

# Installa dipendenze progetto (se usi pyproject con pip)
RUN pip install -e .

# Entry default (puoi sovrascriverlo in compose)
CMD ["python", "run/run_client.py"]