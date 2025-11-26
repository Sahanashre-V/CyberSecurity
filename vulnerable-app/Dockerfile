FROM python:3.10-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# Create the data folder inside Docker
RUN mkdir -p /app/data

COPY . .

RUN python init_db.py

CMD ["python", "app.py"]
