<!DOCTYPE html>
<html lang="uk">
<head>
    <meta charset="UTF-8">
    <title>{{title or 'Bookstore App — Лаб 5'}}</title>
    <link rel="stylesheet" href="/static/css/style.css">
</head>
<body>
    <header>
        <h1>Мережа магазинів коміксів та журналів</h1>
        <nav>
            <a href="/">Головна (Магазини)</a>
            <a href="/magazines">Каталог журналів</a>
            <a href="/sales">Продажі (Каса)</a>
            <a href="/stock">Склад</a>
            <a href="/customers">Покупці</a>
            <a href="/queries">Запити</a>
        </nav>
    </header>
    <div class="container">
        % if defined('msg') and msg:
            <div class="alert-ok">{{msg}}</div>
        % end
        % if defined('err') and err:
            <div class="alert-err">{{err}}</div>
        % end
        {{!base}}
    </div>
</body>
</html>
