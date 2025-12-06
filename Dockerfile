FROM python:3.13-slim

WORKDIR /app

# No build dependencies needed for gunicorn
COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY . .

USER nobody

CMD ["gunicorn", "--config", "gunicorn.conf.py", "api:app"]
