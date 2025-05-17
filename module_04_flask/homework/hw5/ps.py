from flask import Flask, request, abort
import subprocess
import shlex

app = Flask(__name__)

@app.route('/ps', methods=['GET'])
def ps_command():
    # Получаем список аргументов
    args: list[str] = request.args.getlist('arg')
    
    if not args:
        return "No arguments provided for ps command", 400
    
    try:
        # Экранируем каждый аргумент
        safe_args = [shlex.quote(arg) for arg in args]
        # Формируем команду
        cmd = f"ps {' '.join(safe_args)}"
        
        # Выполняем команду
        result = subprocess.run(
            cmd,
            shell=True,
            check=True,
            text=True,
            stdout=subprocess.PIPE,
            stderr=subprocess.PIPE
        )
        
        # Возвращаем результат в теге <pre>
        return f"<pre>{result.stdout}</pre>"
    
    except subprocess.CalledProcessError as e:
        # В случае ошибки возвращаем stderr
        return f"<pre>Error: {e.stderr}</pre>", 400
    except Exception as e:
        return f"<pre>Unexpected error: {str(e)}</pre>", 500

if __name__ == '__main__':
    app.run(debug=True)