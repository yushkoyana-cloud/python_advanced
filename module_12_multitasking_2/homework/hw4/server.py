from http.server import HTTPServer, BaseHTTPRequestHandler
from datetime import datetime
import json


class TimestampHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        try:
            # Извлекаем timestamp из URL
            if self.path.startswith('/timestamp/'):
                timestamp_str = self.path.split('/')[-1]
                timestamp = int(timestamp_str)

                # Конвертируем timestamp в дату
                dt = datetime.fromtimestamp(timestamp)
                date_str = dt.strftime("%Y-%m-%d %H:%M:%S")

                # Отправляем ответ
                self.send_response(200)
                self.send_header('Content-type', 'text/plain')
                self.end_headers()
                self.wfile.write(date_str.encode())
            else:
                self.send_error(404, "Path not found")

        except Exception as e:
            self.send_error(500, f"Server error: {str(e)}")

    def log_message(self, format, *args):
        # Отключаем стандартное логирование
        pass


def run_server():
    server_address = ('127.0.0.1', 8080)
    httpd = HTTPServer(server_address, TimestampHandler)
    print("Сервер запущен на http://127.0.0.1:8080")
    httpd.serve_forever()


if __name__ == "__main__":
    run_server()