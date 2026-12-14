"""The rates service: GET /price?kg=3&zone=north, and GET /health."""

import os

from flask import Flask, request

from rates import price

app = Flask(__name__)


@app.get("/price")
def get_price():
    kg, zone = float(request.args["kg"]), request.args["zone"]
    return {"price": price(kg, zone)}


@app.get("/health")
def health():
    return {"status": "ok", "database": os.environ["DATABASE_HOST"]}
