FROM debian:bookworm-slim

WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    python3 \
    python3-bottle \
    python3-sqlalchemy \
    python3-psycopg2 \
    uwsgi \
    uwsgi-plugin-python3 \
    && rm -rf /var/lib/apt/lists/*

COPY . .

EXPOSE 8085

CMD ["uwsgi", "--ini", "bottle.ini"]