% rebase('base.tpl', title='Редагування журналу', err=err)
<h2>Редагування журналу #{{mag['magazine_id']}}</h2>
<form class="card" action="/magazines/edit/{{mag['magazine_id']}}" method="post">
    <div class="form-row">
        <div class="form-group">
            <label>Назва журналу *</label>
            <input type="text" name="title" value="{{mag['title']}}" required>
        </div>
        <div class="form-group">
            <label>Серія</label>
            <input type="text" name="series" value="{{mag['series'] or ''}}">
        </div>
        <div class="form-group">
            <label>Видавництво *</label>
            <input type="text" name="publisher" value="{{mag['publisher']}}" required>
        </div>
        <div class="form-group" style="max-width:110px;">
            <label>Рік *</label>
            <input type="number" name="year" min="1800" max="2100" value="{{mag['year']}}" required>
        </div>
        <div class="form-group">
            <label>ISBN *</label>
            <input type="text" name="isbn" value="{{mag['isbn']}}" required>
        </div>
    </div>
    <div class="form-row" style="margin-top:12px;">
        <div class="form-group">
            <label>Існуючі автори (Ctrl для вибору кількох)</label>
            <select name="author_ids" multiple size="4">
                % for a in authors:
                <option value="{{a['author_id']}}" {{'selected' if a['author_id'] in selected_authors else ''}}>{{a['full_name']}}</option>
                % end
            </select>
        </div>
        <div class="form-group">
            <label>Додати нових авторів (через кому)</label>
            <input type="text" name="new_authors" placeholder="Напр. Алан Мур, Дейв Ґіббонс">
        </div>
        <div>
            <button type="submit">Зберегти зміни</button>
            <a href="/magazines" class="btn btn-secondary">Скасувати</a>
        </div>
    </div>
</form>
