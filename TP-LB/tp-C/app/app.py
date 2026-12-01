from flask import Flask
import os

app = Flask(__name__)

@app.route('/')
def hello_world():
    server_id = os.environ.get('HOSTNAME', 'inconnu')
    return f"Hey ! Id serveur : {server_id}\n"

if __name__ == '__main__':
    app.run(debug=True, host='0.0.0.0')