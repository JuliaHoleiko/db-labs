% rebase('base.tpl', title='Головна — Огляд магазинів', msg=msg, err=err)
<div style="display:flex; justify-content:space-between; align-items:center;">
    <h2>Аналітика магазинів (подання store_overview)</h2>
    <form action="/cache/sync" method="post" style="margin:0;">
        <button type="submit" class="btn-secondary">Прогріти кеш Memcached</button>
    </form>
</div>

<table>
    <thead>
        <tr>
            <th>ID</th>
            <th>Назва магазину</th>
            <th>Адреса</th>
            <th>Відділів</th>
            <th>Заповненість полиць</th>
            <th>Перелік відділів</th>
            <th>REST API (Кеш)</th>
        </tr>
    </thead>
    <tbody>
        % for s in stores:
        <tr>
            <td>{{s['store_id']}}</td>
            <td><strong>{{s['store_name']}}</strong></td>
            <td>{{s['address']}}</td>
            <td>{{s['departments_count']}}</td>
            <td><span class="badge">{{s['total_occupied']}} / {{s['total_capacity']}}</span></td>
            <td>{{s['departments_list']}}</td>
            <td><a href="http://localhost:8089/store/{{s['store_id']}}" target="_blank">JSON</a></td>
        </tr>
        % end
    </tbody>
</table>

<h2>Останні 10 продажів</h2>
<table>
    <thead>
        <tr>
            <th>ID</th>
            <th>Дата</th>
            <th>Покупець</th>
            <th>Журнал</th>
            <th>Магазин</th>
            <th>Відділ</th>
        </tr>
    </thead>
    <tbody>
        % for sale in recent_sales:
        <tr>
            <td>{{sale['sale_id']}}</td>
            <td>{{sale['sale_date']}}</td>
            <td>{{sale['customer_name']}}</td>
            <td>{{sale['magazine_title']}}</td>
            <td>{{sale['store_name']}}</td>
            <td>{{sale['department_name']}}</td>
        </tr>
        % end
    </tbody>
</table>
