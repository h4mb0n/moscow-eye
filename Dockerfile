FROM python:3.11-slim

LABEL maintainer="ma.tc.ha"
LABEL version="0.2"
LABEL description="Moscow Eye"

RUN apt-get update && apt-get install -y \
    libgl1 \
    libglib2.0-0 \
    && rm -rf /var/lib/apt/lists/*

COPY requirements.txt /app/requirements.txt
RUN pip install --no-cache-dir -r /app/requirements.txt

COPY monitor.py /app/monitor.py
WORKDIR /app

ENV ABSENCE_TIMEOUT=5

CMD ["python", "monitor.py"]
