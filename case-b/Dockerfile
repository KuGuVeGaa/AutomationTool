FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY btc_monitor.py .

RUN mkdir -p /app/logs

ENV PYTHONUNBUFFERED=1

CMD ["python", "btc_monitor.py"]
