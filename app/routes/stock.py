from bottle import request, template
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from config import engine
from utils import format_db_error, redirect_with_flash, get_flash_messages


def setup(app):
    @app.route('/stock')
    def stock_page():
        msg, err = get_flash_messages()
        with engine.connect() as conn:
            stocks = conn.execute(text("""
                SELECT st.department_id, st.magazine_id, st.quantity,
                       s.name AS store_name, d.name AS dept_name, d.capacity,
                       m.title AS magazine_title, m.series
                FROM bookstore_app.stock st
                JOIN bookstore_app.department d ON d.department_id = st.department_id
                JOIN bookstore_app.store s ON s.store_id = d.store_id
                JOIN bookstore_app.magazine m ON m.magazine_id = st.magazine_id
                ORDER BY s.name, d.dept_number, m.title
            """)).mappings().all()
            departments = conn.execute(text("""
                SELECT d.department_id, s.name AS store_name, d.name AS dept_name, d.capacity
                FROM bookstore_app.department d
                JOIN bookstore_app.store s ON s.store_id = d.store_id
                ORDER BY s.name, d.dept_number
            """)).mappings().all()
            magazines = conn.execute(
                text("SELECT magazine_id, title FROM bookstore_app.magazine ORDER BY title")
            ).mappings().all()
        return template('stock', stocks=stocks, departments=departments, magazines=magazines, msg=msg, err=err)

    @app.post('/stock/upsert')
    def upsert_stock():
        try:
            dept_id = int(request.forms.get('department_id'))
            mag_id = int(request.forms.get('magazine_id'))
            qty = int(request.forms.get('quantity'))
            if qty < 0:
                redirect_with_flash('/stock', error='Кількість не може бути відʼємною')
        except (TypeError, ValueError):
            redirect_with_flash('/stock', error='Некоректні числові дані')

        try:
            with engine.begin() as conn:
                conn.execute(text("""
                    INSERT INTO bookstore_app.stock (department_id, magazine_id, quantity)
                    VALUES (:did, :mid, :qty)
                    ON CONFLICT (department_id, magazine_id)
                    DO UPDATE SET quantity = EXCLUDED.quantity
                """), {'did': dept_id, 'mid': mag_id, 'qty': qty})
            redirect_with_flash('/stock', message='Залишок на складі оновлено')
        except SQLAlchemyError as e:
            redirect_with_flash('/stock', error=format_db_error(e))
