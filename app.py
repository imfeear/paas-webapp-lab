
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():
    return """
    <html>
        <head>
            <title>Laboratorio PaaS</title>
        </head>
        <body style="text-align: center; font-family: Arial;">
            <h1>Laboratorio de Computacao em Nuvem</h1>
            <h2>Deployment realizado com sucesso!</h2>
            <p>Aluno: Bruno Reis</p>
            <p>Universidade: Jala University</p>
            <p>Plataforma: Render</p>
            <p>Tecnologia: Python e Flask</p>
            <p>Modelo de servico: PaaS</p>
        </body>
    </html>
    """

if __name__ == "__main__":
    app.run()
