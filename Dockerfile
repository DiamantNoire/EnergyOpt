FROM python:3.12-slim

WORKDIR /app
ENV PYTHONUNBUFFERED=1

RUN apt-get update && apt-get install -y --no-install-recommends \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

COPY pyproject.toml setup.py README.md ./
COPY src ./src

RUN python3 -m pip install --upgrade pip setuptools wheel
RUN python3 -m pip install -e .

EXPOSE 8000
CMD ["uvicorn", "energyopt.api:app", "--host", "0.0.0.0", "--port", "8000"]
