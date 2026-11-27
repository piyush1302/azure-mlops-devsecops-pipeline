FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt && useradd -u 10001 -m mluser
COPY src/ src/
USER 10001

CMD ["python", "src/train.py"]
