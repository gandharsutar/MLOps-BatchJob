FROM python:3.9-slim
WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY run.py .
COPY data.csv .
COPY config.yaml .

ENV PYTHONUNBUFFERED=1

ENTRYPOINT ["python", "run.py"]

CMD ["--input", "data.csv", "--config", "config.yaml", "--output", "metrics.json", "--log-file", "run.log"]