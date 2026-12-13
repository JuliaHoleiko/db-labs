# Лабораторна робота №5 — Вебдодаток над базою даних (Bookstore)

## Структура проєкту
- `docker-compose.yml` — оркестрація всіх сервісів (`postgres_db`, `memcached`, `python_app`, `nginx`, `adminer`).
- `pg-Dockerfile` — образ PostgreSQL 16 із розширенням `pgmemcache`.
- `postgres/schema.sql` та `postgres/data.sql` — схема БД `bookstore_app`, початкові дані, подання (`store_overview`, `customer_purchases`), бізнес-процедура `register_sale` та відкладені тригери синхронізації з Memcached.
- `app/` — Python-додаток на фреймворку **Bottle** + **SQLAlchemy** під керуванням сервера застосунків **uWSGI**.
- `nginx/` — конфігурація вебсервера **Nginx** (порт `8088` — вебдодаток через uWSGI; порт `8089` — прямий REST API до Memcached).

## Інструкція із запуску
1. Перейдіть у папку проєкту в терміналі:
   ```bash
   cd lab5_bookstore_app
   ```
2. Запустіть збірку та старт усіх контейнерів:
   ```bash
   docker compose up -d --build
   ```
3. Через 5–7 секунд відкрийте у браузері:
   - **Вебдодаток (Bottle + uWSGI + Nginx):** http://localhost:8088
   - **REST API з кешу (Memcached + Nginx):** http://localhost:8089/customer/1/purchases
   - **Adminer (керування БД):** http://localhost:8080
