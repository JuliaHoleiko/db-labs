from bottle import template
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from config import engine
from utils import format_db_error, redirect_with_flash, get_flash_messages


def setup(app):
    @app.route('/')
    def index():
        msg, err = get_flash_messages()
        with engine.connect() as conn:
            stores = conn.execute(
                text("SELECT * FROM bookstore_app.store_overview ORDER BY store_id")
            ).mappings().all()
            recent_sales = conn.execute(text("""
                SELECT s.sale_id, s.sale_date, c.full_name AS customer_name,
                       m.title AS magazine_title, st.name AS store_name, d.name AS department_name
                FROM bookstore_app.sale s
                JOIN bookstore_app.customer c ON c.customer_id = s.customer_id
                JOIN bookstore_app.magazine m ON m.magazine_id = s.magazine_id
                JOIN bookstore_app.department d ON d.department_id = s.department_id
                JOIN bookstore_app.store st ON st.store_id = d.store_id
                ORDER BY s.sale_date DESC, s.sale_id DESC
                LIMIT 10
            """)).mappings().all()
        return template('index', stores=stores, recent_sales=recent_sales, msg=msg, err=err)

    @app.post('/cache/sync')
    def force_sync_cache():
        try:
            with engine.begin() as conn:
                conn.execute(text("CALL bookstore_app.sync_all_to_cache()"))
            redirect_with_flash('/', message='Кеш Memcached успішно синхронізовано з БД')
        except SQLAlchemyError as e:
            redirect_with_flash('/', error=format_db_error(e))
