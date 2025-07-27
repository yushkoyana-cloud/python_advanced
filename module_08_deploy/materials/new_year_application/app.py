import os

from flask import Flask, render_template, send_from_directory

root_dir = os.path.dirname(os.path.abspath(__file__))

template_folder = os.path.join(root_dir, "templates")
static_folder = root_dir
# js_directory = os.path.join(template_folder, "js")
# css_directory = os.path.join(template_folder, "css")
# images_directory = os.path.join(template_folder, "images")

app = Flask(__name__, template_folder=template_folder)


@app.route("/")
def index():
    return render_template("index.html")


@app.route("/static/<path:path>")
def send_js(path):
    return send_from_directory(static_folder, path)


# @app.route("/static/<path:path>")
# def send_css(path):
#     return send_from_directory(css_directory, path)
#
#
# @app.route("/static/<path:path>")
# def send_images(path):
#     return send_from_directory(images_directory, path)


if __name__ == "__main__":
    app.run()
