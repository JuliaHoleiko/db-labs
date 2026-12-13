import re
from bottle import request, template
from sqlalchemy import text
from sqlalchemy.exc import SQLAlchemyError
from config import engine
from utils import format_db_error, redirect_with_flash, get_flash_messages


def _attach_authors(conn, mag_id: int, author_ids: list[str], new_authors_raw: str) -> None:
    """Прив'язує існуючих та нових авторів до журналу в межах активної транзакції."""
    for aid in author_ids:
        conn.execute(
            text("""
                INSERT INTO bookstore_app.magazine_author (magazine_id, author_id)
                VALUES (:mag_id, :aid)
                ON CONFLICT DO NOTHING
            """),
            {'mag_id': mag_id, 'aid': int(aid)},
        )

    if new_authors_raw:
        names = [n.strip() for n in new_authors_raw.split(',') if n.strip()]
        for name in names:
            existing_id = conn.execute(
                text("SELECT author_id FROM bookstore_app.author WHERE full_name ILIKE :name"),
                {'name': name},
            ).scalar()
            if not existing_id:
                existing_id = conn.execute(
                    text("INSERT INTO bookstore_app.author (full_name) VALUES (:name) RETURNING author_id"),
                    {'name': name},
                ).scalar_one()

            conn.execute(
                text("""
                    INSERT INTO bookstore_app.magazine_author (magazine_id, author_id)
                    VALUES (:mag_id, :aid)
                    ON CONFLICT DO NOTHING
                """),
                {'mag_id': mag_id, 'aid': existing_id},
            )


def setup(app):
    @app.route('/magazines')
    def list_magazines():
        search = request.query.getunicode('q', '').strip()
        msg, err = get_flash_messages()
        with engine.connect() as conn:
            if search:
                query = text("""
                    SELECT m.*, COALESCE(STRING_AGG(a.full_name, ', '), '—') AS authors
                    FROM bookstore_app.magazine m
                    LEFT JOIN bookstore_app.magazine_author ma ON ma.magazine_id = m.magazine_id
                    LEFT JOIN bookstore_app.author a ON a.author_id = ma.author_id
                    WHERE m.title ILIKE :q OR m.series ILIKE :q OR m.publisher ILIKE :q OR m.isbn ILIKE :q
                    GROUP BY m.magazine_id
                    ORDER BY m.magazine_id
                """)
                magazines = conn.execute(query, {'q': f'%{search}%'}).mappings().all()
            else:
                query = text("""
                    SELECT m.*, COALESCE(STRING_AGG(a.full_name, ', '), '—') AS authors
                    FROM bookstore_app.magazine m
                    LEFT JOIN bookstore_app.magazine_author ma ON ma.magazine_id = m.magazine_id
                    LEFT JOIN bookstore_app.author a ON a.author_id = ma.author_id
                    GROUP BY m.magazine_id
                    ORDER BY m.magazine_id
                """)
                magazines = conn.execute(query).mappings().all()
            authors = conn.execute(
                text("SELECT * FROM bookstore_app.author ORDER BY full_name")
            ).mappings().all()
        return template('magazines', magazines=magazines, authors=authors, search=search, msg=msg, err=err)

    @app.post('/magazines/add')
    def add_magazine():
        title = request.forms.getunicode('title', '').strip()
        series = request.forms.getunicode('series', '').strip() or None
        publisher = request.forms.getunicode('publisher', '').strip()
        year_str = request.forms.getunicode('year', '').strip()
        isbn = request.forms.getunicode('isbn', '').strip()
        author_ids = request.forms.getall('author_ids')
        new_authors_raw = request.forms.getunicode('new_authors', '').strip()

        if not title or not publisher or not isbn:
            redirect_with_flash('/magazines', error='Назва, видавництво та ISBN є обовʼязковими')

        try:
            year = int(year_str)
            if not (1800 <= year <= 2100):
                raise ValueError()
        except ValueError:
            redirect_with_flash('/magazines', error='Рік видання має бути числом від 1800 до 2100')

        if not re.match(r'^[0-9\-X]{10,17}$', isbn):
            redirect_with_flash('/magazines', error='Некоректний формат ISBN (очікується 10–17 символів, цифри та дефіси)')

        try:
            with engine.begin() as conn:
                res = conn.execute(text("""
                    INSERT INTO bookstore_app.magazine (title, series, publisher, year, isbn)
                    VALUES (:title, :series, :publisher, :year, :isbn)
                    RETURNING magazine_id
                """), {'title': title, 'series': series, 'publisher': publisher, 'year': year, 'isbn': isbn})
                mag_id = res.scalar_one()

                _attach_authors(conn, mag_id, author_ids, new_authors_raw)

            redirect_with_flash('/magazines', message='Журнал успішно додано та синхронізовано з кешем')
        except SQLAlchemyError as e:
            redirect_with_flash('/magazines', error=format_db_error(e))

    @app.get('/magazines/edit/<mag_id:int>')
    def edit_magazine_form(mag_id: int):
        _, err = get_flash_messages()
        with engine.connect() as conn:
            mag = conn.execute(
                text("SELECT * FROM bookstore_app.magazine WHERE magazine_id = :id"),
                {'id': mag_id}
            ).mappings().first()
            if not mag:
                redirect_with_flash('/magazines', error='Журнал не знайдено')
            authors = conn.execute(
                text("SELECT * FROM bookstore_app.author ORDER BY full_name")
            ).mappings().all()
            selected = conn.execute(
                text("SELECT author_id FROM bookstore_app.magazine_author WHERE magazine_id = :id"),
                {'id': mag_id}
            ).scalars().all()
        return template('magazine_edit', mag=mag, authors=authors, selected_authors=set(selected), err=err)

    @app.post('/magazines/edit/<mag_id:int>')
    def edit_magazine_submit(mag_id: int):
        title = request.forms.getunicode('title', '').strip()
        series = request.forms.getunicode('series', '').strip() or None
        publisher = request.forms.getunicode('publisher', '').strip()
        year_str = request.forms.getunicode('year', '').strip()
        isbn = request.forms.getunicode('isbn', '').strip()
        author_ids = request.forms.getall('author_ids')
        new_authors_raw = request.forms.getunicode('new_authors', '').strip()

        if not title or not publisher or not isbn:
            redirect_with_flash(f'/magazines/edit/{mag_id}', error='Заповніть усі обовʼязкові поля')

        try:
            year = int(year_str)
            if not (1800 <= year <= 2100):
                raise ValueError()
        except ValueError:
            redirect_with_flash(f'/magazines/edit/{mag_id}', error='Некоректний рік видання')

        try:
            with engine.begin() as conn:
                conn.execute(text("""
                    UPDATE bookstore_app.magazine
                    SET title = :title, series = :series, publisher = :publisher, year = :year, isbn = :isbn
                    WHERE magazine_id = :id
                """), {'title': title, 'series': series, 'publisher': publisher, 'year': year, 'isbn': isbn, 'id': mag_id})

                conn.execute(text("DELETE FROM bookstore_app.magazine_author WHERE magazine_id = :id"), {'id': mag_id})
                _attach_authors(conn, mag_id, author_ids, new_authors_raw)

            redirect_with_flash('/magazines', message='Дані журналу оновлено')
        except SQLAlchemyError as e:
            redirect_with_flash(f'/magazines/edit/{mag_id}', error=format_db_error(e))

    @app.post('/magazines/delete/<mag_id:int>')
    def delete_magazine(mag_id: int):
        try:
            with engine.begin() as conn:
                conn.execute(text("DELETE FROM bookstore_app.magazine WHERE magazine_id = :id"), {'id': mag_id})
            redirect_with_flash('/magazines', message='Журнал видалено з БД та кешу')
        except SQLAlchemyError as e:
            redirect_with_flash('/magazines', error=format_db_error(e))
