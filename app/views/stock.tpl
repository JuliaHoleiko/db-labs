% rebase('base.tpl', title='Склад та залишки', msg=msg, err=err)
<h2>Оновити залишок товару у відділі (перевірка місткості тригером)</h2>
<form class="card" action="/stock/upsert" method="post">
    <div class="form-row">
        <div class="form-group">
            <label>Магазин / Відділ *</label>
            <select name="department_id" required>
                % for d in departments:
                <option value="{{d['department_id']}}">{{d['store_name']}} — {{d['dept_name']}} (макс: {{d['capacity']}})</option>
                % end
            </select>
        </div>
        <div class="form-group">
            <label>Журнал *</label>
            <select name="magazine_id" required>
                % for m in magazines:
                <option value="{{m['magazine_id']}}">{{m['title']}}</option>
                % end
            </select>
        </div>
        <div class="form-group" style="max-width:140px;">
            <label>Нова кількість *</label>
            <input type="number" name="quantity" min="0" value="10" required>
        </div>
        <div>
            <button type="submit">Зберегти залишок</button>
        </div>
    </div>
</form>

<h2>Поточні залишки на складах</h2>
<table>
    <thead>
        <tr>
            <th>Магазин</th>
            <th>Відділ</th>
            <th>Місткість відділу</th>
            <th>Журнал</th>
            <th>Серія</th>
            <th>В наявності (шт.)</th>
        </tr>
    </thead>
    <tbody>
        % for st in stocks:
        <tr>
            <td>{{st['store_name']}}</td>
            <td>{{st['dept_name']}}</td>
            <td>{{st['capacity']}}</td>
            <td><strong>{{st['magazine_title']}}</strong></td>
            <td>{{st['series'] or '—'}}</td>
            <td><span class="badge">{{st['quantity']}}</span></td>
        </tr>
        % end
    </tbody>
</table>
