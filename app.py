from flask import Flask, request, jsonify
import random
import string

app = Flask(__name__)


def generar_aleatoria():

    mayus = string.ascii_uppercase
    minus = string.ascii_lowercase
    nums = string.digits
    simb = "!@#$%&*?"

    password = (
        random.choice(mayus) +
        random.choice(minus) +
        random.choice(nums) +
        random.choice(simb)
    )

    todos = mayus + minus + nums + simb

    while len(password) < 12:
        password += random.choice(todos)

    return password


def generar_basada(texto):

    texto = texto.strip()

    palabras = texto.split()

    nueva = ""

    for palabra in palabras:

        palabra = palabra.capitalize()

        palabra = (
            palabra
            .replace("a", "@")
            .replace("A", "@")
            .replace("e", "3")
            .replace("E", "3")
            .replace("i", "1")
            .replace("I", "1")
            .replace("o", "0")
            .replace("O", "0")
            .replace("s", "$")
            .replace("S", "$")
        )

        nueva += palabra

    password = nueva

    password += random.choice("!@#$%&*?")
    password += str(random.randint(10, 99))

    extras = (
        string.ascii_uppercase +
        string.ascii_lowercase +
        string.digits
    )

    while len(password) < 12:
        password += random.choice(extras)

    return password


def validar(password):

    return {
        "longitud": len(password) >= 12,
        "mayuscula": any(c.isupper() for c in password),
        "minuscula": any(c.islower() for c in password),
        "numero": any(c.isdigit() for c in password),
        "simbolo": any(c in "!@#$%&*?" for c in password),
        "espacios": " " not in password
    }


@app.route("/")
def inicio():

    with open("index.html", encoding="utf-8") as archivo:
        return archivo.read()


@app.route("/generar", methods=["POST"])
def generar():

    datos = request.json
    texto = datos.get("texto", "")

    passwords = []

    for _ in range(3):

        if texto.strip():
            passwords.append(
                generar_basada(texto)
            )
        else:
            passwords.append(
                generar_aleatoria()
            )

    return jsonify(passwords)


@app.route("/validar", methods=["POST"])
def validar_password():

    datos = request.json

    password = datos.get(
        "password",
        ""
    )

    return jsonify(
        validar(password)
    )


if __name__ == "__main__":
    app.run(debug=True)