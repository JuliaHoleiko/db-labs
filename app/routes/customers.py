from bottle import request, template
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from config import engine
from utils import format_db_error, redirect_with_flash, get_flash_messages


def setup(app):
    @app.route('/customers')
    def customers_page():
        msg, err = get_flash_messages()
        with engine.connect() as conn:
            customers = conn.execute(text("""
                SELECT c.*, s.name AS best_store_name
                FROM bookstore_app.customer c
                LEFT JOIN bookstore_app.store s ON s.store_id = c.best_store_id
                ORDER BY c.customer_id
            """)).mappings().all()
        return template('customers', customers=customers, msg=msg, err=err)

    @app.post('/customers/add')
    def add_customer():
        full_name = request.forms.getunicode('full_name', '').strip()
        email = request.forms.getunicode('email', '').strip()
        birth_date = request.forms.getunicode('birth_date', '').strip()
        phone = request.forms.getunicode('phone', '').strip() or None
        address = request.forms.getunicode('address', '').strip() or None

        if not full_name or not email or not birth_date:
            redirect_with_flash('/customers', error='ПІБ, Email та дата народження обовʼязкові')

        try:
            with engine.begin() as conn:
                conn.execute(text("""
                    INSERT INTO bookstore_app.customer (full_name, email, birth_date, phone, address)
                    VALUES (:name, :email, :bdate, :phone, :addr)
                """), {'name': full_name, 'email': email, 'bdate': birth_date, 'phone': phone, 'addr': address})
            redirect_with_flash('/customers', message='Покупця додано')
        except SQLAlchemyError as e:
            redirect_with_flash('/customers', error=format_db_error(e))

    @app.route('/customers/<cust_id:int>')
    def customer_details(cust_id: int):
        with engine.connect() as conn:
            customer = conn.execute(text("""
                SELECT c.*, s.name AS best_store_name
                FROM bookstore_app.customer c
                LEFT JOIN bookstore_app.store s ON s.store_id = c.best_store_id
                WHERE c.customer_id = :id
            """), {'id': cust_id}).mappings().first()
            if not customer:
                redirect_with_flash('/customers', error='Покупця не знайдено')
            purchases = conn.execute(
                text("SELECT * FROM bookstore_app.get_customer_purchases(:id)"),
                {'id': cust_id}
            ).mappings().all()
        return template('customer_detail', customer=customer, purchases=purchases)
