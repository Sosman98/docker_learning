FROM python:3.8-slim

workdir /app

COPY requirements.txt .
RUN python -m pip install --no-cache-dir -r requirements.txt

COPY . .   

EXPOSE 5003

CMD ["python", "app2.py"]