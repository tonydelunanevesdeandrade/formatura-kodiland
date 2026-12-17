from flask import Flask, send_from_directory

# Inicialização do aplicativo
app = Flask(__name__)


# Página principal
@app.route("/")
def home():
    return send_from_directory(".", "index.html")


# Arquivo de estilos CSS
@app.route("/style.css")
def style():
    return send_from_directory(".", "style.css")


# Inicialização do servidor
if __name__ == "__main__":
    app.run(debug=True)
