from flask import Flask, request
import requests
import os

app = Flask(__name__)

CLIENT_ID = os.getenv("CLIENT_ID")
CLIENT_SECRET = os.getenv("CLIENT_SECRET")
REDIRECT_URI = os.getenv("REDIRECT_URI")

@app.route("/")
def home():
    return "Mercado Libre OAuth funcionando"

@app.route("/callback")
def callback():

    code = request.args.get("code")

    if not code:
        return "No se recibió el código OAuth"

    response = requests.post(
        "https://api.mercadolibre.com/oauth/token",
        data={
            "grant_type": "authorization_code",
            "client_id": CLIENT_ID,
            "client_secret": CLIENT_SECRET,
            "code": code,
            "redirect_uri": REDIRECT_URI
        }
    )

    data = response.json()

    return f"""
    <h2>Autorización exitosa</h2>
    <pre>{data}</pre>
    """
