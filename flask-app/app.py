from flask import Flask, jsonify, request

app = Flask(__name__)

@app.route("/")
def index():
    return """
<!DOCTYPE html>
<html lang="ru">
<head>
    <meta charset="UTF-8">
    <title>flask.local</title>
</head>
<body>
    <h1>flask.local работает через Nginx Reverse Proxy</h1>
    <p>Эта страница создана Flask-приложением.</p>
    <p><a href="/api/status">Проверить API</a></p>
</body>
</html>
"""

@app.route("/api/status")
def status():
    return jsonify({
        "status": "ok",
        "app": "flask.local",
        "framework": "Flask",
        "backend": "127.0.0.1:5000",
        "reverse_proxy": "Nginx",
        "client_ip": request.headers.get("X-Real-IP", request.remote_addr)
    })

if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000)
