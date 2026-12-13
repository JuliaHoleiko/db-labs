from urllib.parse import quote, urlencode
from bottle import request, redirect


def format_db_error(err: Exception) -> str:
    """Перетворює технічну помилку PostgreSQL (зокрема RAISE EXCEPTION з тригерів) на зрозуміле повідомлення."""
    raw = str(getattr(err, 'orig', err))
    if 'CONTEXT:' in raw:
        raw = raw.split('CONTEXT:')[0]
    if 'DETAIL:' in raw:
        parts = raw.split('DETAIL:')
        raw = f"{parts[0].strip()} ({parts[1].strip()})"
    return raw.strip()


def redirect_with_flash(url: str, *, message: str = '', error: str = '') -> None:
    """Виконує HTTP-редірект із коректним UTF-8 URL-кодуванням flash-повідомлень."""
    params = {}
    if message:
        params['msg'] = message
    if error:
        params['err'] = error
    target = f"{url}?{urlencode(params, quote_via=quote)}" if params else url
    redirect(target)


def get_flash_messages() -> tuple[str, str]:
    """Зчитує та декодує flash-повідомлення (msg, err) із query-параметрів запиту в UTF-8."""
    return (
        request.query.getunicode('msg', ''),
        request.query.getunicode('err', ''),
    )
