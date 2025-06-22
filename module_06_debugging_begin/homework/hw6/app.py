from flask import Flask, url_for, Response

app = Flask(__name__)

def has_no_empty_params(rule):
    defaults = rule.defaults if rule.defaults is not None else ()
    arguments = rule.arguments if rule.arguments is not None else ()
    return len(defaults) >= len(arguments)

@app.route("/dogs")
def dogs():
    return 'Страница с пёсиками'

@app.route("/cats")
def cats():
    return 'Страница с котиками'

@app.route("/cats/<int:cat_id>")
def cat_page(cat_id):
    return f'Страница с котиком {cat_id}'

@app.route("/index")
def index():
    return 'Главная страница'

@app.errorhandler(404)
def page_not_found(e):
    links = []
    for rule in app.url_map.iter_rules():
        # Фильтруем маршруты, которые можно открыть в браузере
        # и маршруты, которые требуют параметров
        if "GET" in rule.methods and has_no_empty_params(rule):
            url = url_for(rule.endpoint, **(rule.defaults or {}))
            links.append((url, rule.endpoint))

    # Формируем HTML-ответ с кликабельными ссылками
    response = [
        "<h1>404 - Страница не найдена</h1>",
        "<h2>Доступные страницы:</h2>",
        "<ul>",
        *[f"<li><a href='{url}'>{url} (endpoint: {endpoint})</a></li>" for url, endpoint in links],
        "</ul>"
    ]

    return Response("\n".join(response), status=404, mimetype='text/html')

if __name__ == '__main__':
    app.run(debug=True)
