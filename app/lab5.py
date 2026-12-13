import os
import bottle
from bottle import static_file
from routes import register_routes

app = application = bottle.Bottle()

# Шлях до HTML-шаблонів (.tpl)
bottle.TEMPLATE_PATH.insert(0, os.path.join(os.path.dirname(__file__), 'views'))


@app.route('/static/<filename:path>')
def serve_static(filename: str):
    return static_file(filename, root=os.path.join(os.path.dirname(__file__), 'static'))


# Підключення всіх модулів маршрутів
register_routes(app)

if __name__ == '__main__':
    bottle.run(app=app, host='0.0.0.0', port=8085, debug=True)
