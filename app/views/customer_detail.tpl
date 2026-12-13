% rebase('base.tpl', title='Історія покупок клієнта')
<p><a href="/customers" class="btn btn-secondary">&larr; Назад до списку покупців</a></p>
<h2>Покупець: {{customer['full_name']}}</h2>
<p>
    <strong>Email:</strong> {{customer['email']}} |
    <strong>Телефон:</strong> {{customer['phone'] or '—'}} |
    <strong>Улюблений магазин:</strong> <span class="badge">{{customer['best_store_name'] or 'Не визначено'}}</span>
</p>

<h3>Історія покупок (функція get_customer_purchases)</h3>
% if purchases:
<table>
    <thead>
        <tr>
            <th>ID продажу</th>
            <th>Дата</th>
            <th>Журнал</th>
            <th>Серія</th>
            <th>Магазин</th>
            <th>Відділ</th>
        </tr>
    </thead>
    <tbody>
        % for p in purchases:
        <tr>
            <td>{{p['sale_id']}}</td>
            <td>{{p['sale_date']}}</td>
            <td><strong>{{p['magazine_title']}}</strong></td>
            <td>{{p['magazine_series'] or '—'}}</td>
            <td>{{p['store_name']}}</td>
            <td>{{p['department_name']}}</td>
        </tr>
        % end
    </tbody>
</table>
% else:
<p>У цього покупця ще немає зареєстрованих покупок.</p>
% end
