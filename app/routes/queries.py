from bottle import request, template
from sqlalchemy import text
from config import engine
from utils import get_flash_messages

# =====================================================================
# Запити варіанта 21 (продавець журналів/коміксів).
# Кожен запит параметризований; значення за замовчуванням збігаються
# з прикладами з ЛР3.
# =====================================================================

QUERIES = [
    {
        'key': 'q1',
        'title': '1. Які журнали було куплено певним покупцем?',
        'sql': """
SELECT m.title, m.series, m.isbn, s.sale_date
FROM bookstore_app.sale s
JOIN bookstore_app.magazine m ON m.magazine_id = s.magazine_id
WHERE s.customer_id = :customer_id
ORDER BY s.sale_date""",
        'params': ['customer_id'],
    },
    {
        'key': 'q2',
        'title': '2. Як називається журнал із заданим ISBN?',
        'sql': """
SELECT title
FROM bookstore_app.magazine
WHERE isbn = :isbn""",
        'params': ['isbn'],
    },
    {
        'key': 'q3',
        'title': '3. Який ISBN у журналу із заданою назвою?',
        'sql': """
SELECT title, isbn
FROM bookstore_app.magazine
WHERE title = :title""",
        'params': ['title'],
    },
    {
        'key': 'q4',
        'title': '4. Коли журнал купили?',
        'sql': """
SELECT m.title, s.sale_date, c.full_name AS buyer, st.name AS store
FROM bookstore_app.magazine m
JOIN bookstore_app.sale       s  ON s.magazine_id   = m.magazine_id
JOIN bookstore_app.customer   c  ON c.customer_id   = s.customer_id
JOIN bookstore_app.department d  ON d.department_id = s.department_id
JOIN bookstore_app.store      st ON st.store_id     = d.store_id
WHERE m.magazine_id = :magazine_id
ORDER BY s.sale_date""",
        'params': ['magazine_id'],
    },
    {
        'key': 'q5',
        'title': '5. Хто з покупців купив журнал понад місяць тому?',
        'sql': """
SELECT DISTINCT c.customer_id, c.full_name, c.email
FROM bookstore_app.sale s
JOIN bookstore_app.customer c ON c.customer_id = s.customer_id
WHERE s.sale_date < CURRENT_DATE - INTERVAL '1 month'
ORDER BY c.customer_id""",
        'params': [],
    },
    {
        'key': 'q6',
        'title': '6. Знайти покупця рідкісних журналів (сумарний залишок від 1 до N шт.)',
        'sql': """
SELECT DISTINCT c.full_name, c.email
FROM bookstore_app.sale s
JOIN bookstore_app.customer c ON c.customer_id = s.customer_id
WHERE s.magazine_id IN (SELECT magazine_id
                        FROM bookstore_app.stock
                        GROUP BY magazine_id
                        HAVING SUM(quantity) BETWEEN 1 AND :rare_limit)""",
        'params': ['rare_limit'],
    },
    {
        'key': 'q7',
        'title': '7. Яка кількість покупців користується певним магазином?',
        'sql': """
SELECT st.name, COUNT(DISTINCT s.customer_id) AS customers_count
FROM bookstore_app.store st
JOIN bookstore_app.department d ON d.store_id = st.store_id
LEFT JOIN bookstore_app.sale s  ON s.department_id = d.department_id
WHERE st.name = :store_name
GROUP BY st.name""",
        'params': ['store_name'],
    },
    {
        'key': 'q8',
        'title': '8. Скільки покупців молодших за N років?',
        'sql': """
SELECT COUNT(*) AS under_age
FROM bookstore_app.customer
WHERE age(CURRENT_DATE, birth_date) < make_interval(years => :max_age)""",
        'params': ['max_age'],
    },
]

DEFAULTS = {
    'customer_id': '1',
    'isbn': '978-4-0631-0001-7',
    'title': 'Akira',
    'magazine_id': '3',
    'rare_limit': '5',
    'store_name': 'Комікс-Центр',
    'max_age': '20',
}

LABELS = {
    'title': 'Назва', 'series': 'Серія', 'isbn': 'ISBN', 'sale_date': 'Дата продажу', 'store_name': 'Магазин',
    'publisher': 'Видавництво', 'year': 'Рік', 'buyer': 'Покупець', 'customer_id': 'ID', 'full_name': 'ПІБ',
    'email': 'Email', 'first_purchase': 'Перша покупка', 'rare_magazine': 'Рідкісний журнал',
    'total_left': 'Залишок, шт.', 'customers_count': 'Кількість покупців', 'birth_date': 'Дата народження',
    'age_years': 'Вік', 'store': 'Магазин', 'name': 'Магазин', 'under_age': 'Кількість покупців',
}

INT_PARAMS = {'customer_id', 'magazine_id', 'rare_limit', 'max_age'}


def _read_params():
    params, errors = {}, []
    for name, default in DEFAULTS.items():
        raw = request.query.getunicode(name, default).strip() or default
        if name in INT_PARAMS:
            try:
                value = int(raw)
                if value <= 0:
                    raise ValueError
            except ValueError:
                errors.append(f'Параметр «{name}» має бути додатним цілим числом')
                value = int(default)
            params[name] = value
        else:
            params[name] = raw
    return params, errors


def setup(app):
    @app.route('/queries')
    def queries_page():
        msg, err = get_flash_messages()
        params, errors = _read_params()
        if errors:
            err = '; '.join(errors)
        results = {}
        with engine.connect() as conn:
            for q in QUERIES:
                bind = {p: params[p] for p in q['params']}
                rows = conn.execute(text(q['sql']), bind).mappings().all()
                results[q['key']] = {'columns': list(rows[0].keys()) if rows else [], 'rows': rows}
            customers = conn.execute(
                text("SELECT customer_id, full_name FROM bookstore_app.customer ORDER BY customer_id")
            ).mappings().all()
            magazines = conn.execute(
                text("SELECT magazine_id, title FROM bookstore_app.magazine ORDER BY magazine_id")
            ).mappings().all()
            stores = conn.execute(
                text("SELECT store_id, name FROM bookstore_app.store ORDER BY store_id")
            ).mappings().all()
        return template('queries', queries=QUERIES, results=results, params=params,
                        customers=customers, magazines=magazines, stores=stores,
                        labels=LABELS, own={q['key']: q['params'] for q in QUERIES},
                        msg=msg, err=err)
