from fastapi import FastAPI
from fastapi.responses import FileResponse
import requests
import random

app = FastAPI()

@app.get("/")
def home():
    return FileResponse("static/index.html")


def get_radio():
    
    url = "https://de1.api.radio-browser.info/json/stations/topclick/200"

    radios = requests.get(url).json()

    radios_filtradas = []

    capitales = [
        "Paris","London","Madrid","Berlin","Rome",
        "Tokyo","Beijing","Moscow","Buenos Aires",
        "Montevideo","Washington","Ottawa"
    ]

    for r in radios:

        city = r.get("state","")

        if city not in capitales and city != "":
            radios_filtradas.append(r)

    if not radios_filtradas:
        return {"name":"Sin radios","country":"","city":"","stream":""}

    radio = random.choice(radios_filtradas)

    return {
        "name": radio["name"],
        "country": radio["country"],
        "city": radio.get("state",""),
        "stream": radio["url_resolved"]
    }


@app.get("/random-radio")
def random_radio():
    return get_radio()