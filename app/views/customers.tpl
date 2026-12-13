% rebase('base.tpl', title='Покупці', msg=msg, err=err)
<h2>Зареєструвати нового покупця</h2>
<form class="card" action="/customers/add" method="post">
    <div class="form-row">
        <div class="form-group">
            <label>ПІБ покупця *</label>
            <input type="text" name="full_name" required placeholder="Іваненко Іван Іванович">
        </div>
        <div class="form-group">
            <label>Email *</label>
            <input type="email" name="email" required placeholder="ivan@example.com">
        </div>
        <div class="form-group" style="max-width:150px;">
            <label>Дата народження *</label>
            <input type="date" name="birth_date" required>
        </div>
        <div class="form-group">
            <label>Телефон</label>
            <input type="text" name="phone" placeholder="+380501234567">
        </div>
        <div class="form-group">
            <label>Адреса</label>
            <input type="text" name="address" placeholder="м. Львів...">
        </div>
        <div>
            <button type="submit">Додати покупця</button>
        </div>
    </div>
</form>

<h2>Список покупців</h2>
<table>
    <thead>
        <tr>
            <th>ID</th>
            <th>ПІБ</th>
            <th>Email</th>
            <th>Телефон</th>
            <th>Рекомендований магазин (авто)</th>
            <th>Історія покупок</th>
            <th>Кеш (JSON)</th>
        </tr>
    </thead>
    <tbody>
        % for c in customers:
        <tr>
            <td>{{c['customer_id']}}</td>
            <td><strong>{{c['full_name']}}</strong></td>
            <td>{{c['email']}}</td>
            <td>{{c['phone'] or '—'}}</td>
            <td>{{c['best_store_name'] or 'Ще немає покупок'}}</td>
            <td><a href="/customers/{{c['customer_id']}}" class="btn">Переглянути покупки</a></td>
            <td>
                <a href="http://localhost:8089/customer/{{c['customer_id']}}" target="_blank">Профіль</a> |
                <a href="http://localhost:8089/customer/{{c['customer_id']}}/purchases" target="_blank">Покупки</a>
            </td>
        </tr>
        % end
    </tbody>
</table>
