% rebase('base.tpl', title='Каталог журналів', msg=msg, err=err)
<h2>Додати новий журнал</h2>
<form class="card" action="/magazines/add" method="post">
    <div class="form-row">
        <div class="form-group">
            <label>Назва журналу *</label>
            <input type="text" name="title" required placeholder="Напр. Watchmen">
        </div>
        <div class="form-group">
            <label>Серія</label>
            <input type="text" name="series" placeholder="Напр. Watchmen">
        </div>
        <div class="form-group">
            <label>Видавництво *</label>
            <input type="text" name="publisher" required placeholder="DC Comics">
        </div>
        <div class="form-group" style="max-width:110px;">
            <label>Рік *</label>
            <input type="number" name="year" min="1800" max="2100" required value="2026">
        </div>
        <div class="form-group">
            <label>ISBN *</label>
            <input type="text" name="isbn" required placeholder="978-1-4012-4525-2">
        </div>
    </div>
    <div class="form-row" style="margin-top:12px;">
        <div class="form-group">
            <label>Існуючі автори (Ctrl для вибору кількох)</label>
            <select name="author_ids" multiple size="3">
                % for a in authors:
                <option value="{{a['author_id']}}">{{a['full_name']}}</option>
                % end
            </select>
        </div>
        <div class="form-group">
            <label>Або додайте нових авторів (через кому)</label>
            <input type="text" name="new_authors" placeholder="Напр. Алан Мур, Дейв Ґіббонс">
        </div>
        <div>
            <button type="submit">Додати журнал</button>
        </div>
    </div>
</form>

<h2>Каталог журналів</h2>
<form method="get" action="/magazines" style="margin-bottom:16px; display:flex; gap:10px;">
    <input type="text" name="q" value="{{search}}" placeholder="Пошук за назвою, серією, видавцем або ISBN..." style="width:340px;">
    <button type="submit">Знайти</button>
    % if search:
        <a href="/magazines" class="btn btn-secondary">Скинути</a>
    % end
</form>

<table>
    <thead>
        <tr>
            <th>ID</th>
            <th>Назва</th>
            <th>Серія</th>
            <th>Автори</th>
            <th>Видавництво</th>
            <th>Рік</th>
            <th>ISBN</th>
            <th>Кеш</th>
            <th>Дії</th>
        </tr>
    </thead>
    <tbody>
        % for m in magazines:
        <tr>
            <td>{{m['magazine_id']}}</td>
            <td><strong>{{m['title']}}</strong></td>
            <td>{{m['series'] or '—'}}</td>
            <td>{{m['authors']}}</td>
            <td>{{m['publisher']}}</td>
            <td>{{m['year']}}</td>
            <td>{{m['isbn']}}</td>
            <td><a href="http://localhost:8089/magazine/{{m['magazine_id']}}" target="_blank">JSON</a></td>
            <td style="white-space:nowrap;">
                <a href="/magazines/edit/{{m['magazine_id']}}" class="btn btn-secondary">Ред.</a>
                <form action="/magazines/delete/{{m['magazine_id']}}" method="post" style="display:inline;" onsubmit="return confirm('Видалити журнал?');">
                    <button type="submit" class="btn-danger">Вид.</button>
                </form>
            </td>
        </tr>
        % end
    </tbody>
</table>
