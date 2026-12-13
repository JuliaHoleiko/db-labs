% rebase('base.tpl', title='Оформлення продажів', msg=msg, err=err)
<h2>Оформити новий продаж (процедура register_sale)</h2>
<form class="card" action="/sales/add" method="post">
    <div class="form-row">
        <div class="form-group">
            <label>Покупець *</label>
            <select name="customer_id" required>
                % for c in customers:
                <option value="{{c['customer_id']}}">{{c['full_name']}} ({{c['email']}})</option>
                % end
            </select>
        </div>
        <div class="form-group">
            <label>Магазин / Відділ *</label>
            <select name="department_id" required>
                % for d in departments:
                <option value="{{d['department_id']}}">{{d['store_name']}} — Відділ №{{d['dept_number']}} ({{d['dept_name']}})</option>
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
        <div class="form-group" style="max-width:150px;">
            <label>Дата продажу</label>
            <input type="date" name="sale_date" value="{{today}}" required>
        </div>
        <div>
            <button type="submit">Провести продаж</button>
        </div>
    </div>
</form>

<h2>Історія всіх продажів</h2>
<table>
    <thead>
        <tr>
            <th>ID</th>
            <th>Дата</th>
            <th>Покупець</th>
            <th>Журнал</th>
            <th>Магазин</th>
            <th>Відділ</th>
            <th>Дія</th>
        </tr>
    </thead>
    <tbody>
        % for s in sales:
        <tr>
            <td>{{s['sale_id']}}</td>
            <td>{{s['sale_date']}}</td>
            <td><a href="/customers/{{s['customer_id']}}">{{s['customer_name']}}</a></td>
            <td>{{s['magazine_title']}}</td>
            <td>{{s['store_name']}}</td>
            <td>{{s['department_name']}}</td>
            <td>
                <form action="/sales/delete/{{s['sale_id']}}" method="post" style="margin:0;" onsubmit="return confirm('Скасувати продаж і повернути товар на склад?');">
                    <button type="submit" class="btn-danger">Скасувати</button>
                </form>
            </td>
        </tr>
        % end
    </tbody>
</table>
