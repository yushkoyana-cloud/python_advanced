
from flask import Flask
import subprocess

app = Flask(__name__)


@app.route("/uptime", methods=['GET'])
def uptime() -> str:
    try:
        # Запускаем команду uptime и захватываем вывод
        result = subprocess.run(['uptime', '-p'], capture_output=True, text=True, check=True)
        uptime = result.stdout.strip()
        return f"Current uptime is {uptime}"
    except subprocess.CalledProcessError as e:
        return f"Error getting uptime: {e.stderr}", 500


if __name__ == '__main__':
    app.run(debug=True)

