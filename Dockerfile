FROM python:alpine

WORKDIR /app

COPY . .

RUN set -euxfab; \
  python3 -m pip install -r requirements.txt;

CMD ["python", "api.py"]
