from datetime import date
from bottle import request, template
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from config import engine
from utils import format_db_error, redirect_with_flash, get_flash_messages


def setup(app):
    @app.route('/sales')
    def sales_page():
        msg, err = get_flash_messages()
        with engine.connect() as conn:
            customers = conn.execute(
                text("SELECT customer_id, full_name, email FROM bookstore_app.customer ORDER BY full_name")
            ).mappings().all()
            departments = conn.execute(text("""
                SELECT d.department_id, s.name AS store_name, d.dept_number, d.name AS dept_name
                FROM bookstore_app.department d
                JOIN bookstore_app.store s ON s.store_id = d.store_id
                ORDER BY s.name, d.dept_number
            """)).mappings().all()
            magazines = conn.execute(
                text("SELECT magazine_id, title, series FROM bookstore_app.magazine ORDER BY title")
            ).mappings().all()
            sales = conn.execute(text("""
                SELECT s.sale_id, s.sale_date, c.customer_id, c.full_name AS customer_name,
                       m.title AS magazine_title, st.name AS store_name, d.name AS department_name
                FROM bookstore_app.sale s
                JOIN bookstore_app.customer c ON c.customer_id = s.customer_id
                JOIN bookstore_app.magazine m ON m.magazine_id = s.magazine_id
                JOIN bookstore_app.department d ON d.department_id = s.department_id
                JOIN bookstore_app.store st ON st.store_id = d.store_id
                ORDER BY s.sale_date DESC, s.sale_id DESC
            """)).mappings().all()
        return template(
            'sales',
            customers=customers,
            departments=departments,
            magazines=magazines,
            sales=sales,
            today=date.today().isoformat(),
            msg=msg,
            err=err,
        )

    @app.post('/sales/add')
    def create_sale():
        try:
            cust_id = int(request.forms.get('customer_id'))
            dept_id = int(request.forms.get('department_id'))
            mag_id = int(request.forms.get('magazine_id'))
            sale_date = request.forms.get('sale_date') or date.today().isoformat()
        except (TypeError, ValueError):
            redirect_with_flash('/sales', error='Некоректні параметри продажу')

        try:
            with engine.begin() as conn:
                conn.execute(
                    text("CALL bookstore_app.register_sale(:cid, :did, :mid, :sdate)"),
                    {'cid': cust_id, 'did': dept_id, 'mid': mag_id, 'sdate': sale_date}
                )
            redirect_with_flash(
                '/sales',
                message='Продаж успішно зареєстровано! Залишки, улюблений магазин та кеш оновлено.'
            )
        except SQLAlchemyError as e:
            redirect_with_flash('/sales', error=format_db_error(e))

    @app.post('/sales/delete/<sale_id:int>')
    def delete_sale(sale_id: int):
        try:
            with engine.begin() as conn:
                conn.execute(text("DELETE FROM bookstore_app.sale WHERE sale_id = :id"), {'id': sale_id})
            redirect_with_flash('/sales', message='Продаж скасовано, товар повернуто на склад')
        except SQLAlchemyError as e:
            redirect_with_flash('/sales', error=format_db_error(e))
