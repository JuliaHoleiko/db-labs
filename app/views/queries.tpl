% rebase('base.tpl', title='Запити варіанта 21', msg=msg, err=err)
<h2>Запити варіанта 21</h2>
<p style="color:#475569; margin-top:-4px;">Кожен запит виконується над БД PostgreSQL з параметрами з форми. Під кожним запитом наведено його SQL-текст.</p>

% for q in queries:
% res = results[q['key']]
<div class="card" id="{{q['key']}}" style="background:#f8fafc; padding:16px; border-radius:6px; border:1px solid #e2e8f0; margin-bottom:20px;">
    <h3 style="margin:0 0 10px 0; color:#0f172a;">{{q['title']}}</h3>

    <form action="/queries#{{q['key']}}" method="get" style="margin:0 0 8px 0;">
        % for name, value in params.items():
        %   if name not in own[q['key']]:
        <input type="hidden" name="{{name}}" value="{{value}}">
        %   end
        % end
        <div class="form-row">
        % if q['key'] == 'q1':
            <div class="form-group"><label>Покупець</label>
                <select name="customer_id">
                % for c in customers:
                    <option value="{{c['customer_id']}}" {{'selected' if c['customer_id'] == params['customer_id'] else ''}}>{{c['customer_id']}} — {{c['full_name']}}</option>
                % end
                </select></div>
        % elif q['key'] == 'q2':
            <div class="form-group"><label>ISBN</label><input type="text" name="isbn" value="{{params['isbn']}}"></div>
        % elif q['key'] == 'q3':
            <div class="form-group"><label>Назва журналу</label><input type="text" name="title" value="{{params['title']}}"></div>
        % elif q['key'] == 'q4':
            <div class="form-group"><label>Журнал</label>
                <select name="magazine_id">
                % for m in magazines:
                    <option value="{{m['magazine_id']}}" {{'selected' if m['magazine_id'] == params['magazine_id'] else ''}}>{{m['title']}}</option>
                % end
                </select></div>
        % elif q['key'] == 'q6':
            <div class="form-group" style="max-width:220px;"><label>Рідкісний, якщо залишок ≤ N</label><input type="number" min="1" name="rare_limit" value="{{params['rare_limit']}}"></div>
        % elif q['key'] == 'q7':
            <div class="form-group"><label>Магазин</label>
                <select name="store_name">
                % for s in stores:
                    <option value="{{s['name']}}" {{'selected' if s['name'] == params['store_name'] else ''}}>{{s['name']}}</option>
                % end
                </select></div>
        % elif q['key'] == 'q8':
            <div class="form-group" style="max-width:220px;"><label>Молодші за N років</label><input type="number" min="1" name="max_age" value="{{params['max_age']}}"></div>
        % end
        % if own[q['key']]:
            <div><button type="submit">Виконати</button></div>
        % end
        </div>
    </form>

    <details>
        <summary style="cursor:pointer; color:#2563eb; font-size:13px;">SQL-запит</summary>
        <pre style="background:#1e293b; color:#e2e8f0; padding:10px 12px; border-radius:4px; font-size:12px; overflow-x:auto;">{{q['sql'].strip()}}</pre>
    </details>

    % if res['rows']:
    <table style="margin-bottom:0;">
        <thead><tr>
        % for col in res['columns']:
            <th>{{labels.get(col, col)}}</th>
        % end
        </tr></thead>
        <tbody>
        % for row in res['rows']:
            <tr>
            % for col in res['columns']:
                <td>{{row[col] if row[col] is not None else '—'}}</td>
            % end
            </tr>
        % end
        </tbody>
    </table>
    % else:
    <p style="margin:10px 0 0 0; color:#991b1b;">Нічого не знайдено.</p>
    % end
</div>
% end
