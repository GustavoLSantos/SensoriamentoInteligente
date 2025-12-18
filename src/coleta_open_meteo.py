import requests
import pandas as pd
from datetime import date, timedelta

cidades = [
    {"cidade": "Salvador", "lat": -12.9777, "lon": -38.5016},
    {"cidade": "Recife", "lat": -8.0476, "lon": -34.8770},
    {"cidade": "Fortaleza", "lat": -3.7319, "lon": -38.5267},
    {"cidade": "Natal", "lat": -5.7945, "lon": -35.2110},
    {"cidade": "João Pessoa", "lat": -7.1150, "lon": -34.8641},
    {"cidade": "Maceió", "lat": -9.6498, "lon": -35.7089},
    {"cidade": "Aracaju", "lat": -10.9472, "lon": -37.0731},
    {"cidade": "São Luís", "lat": -2.5307, "lon": -44.3068},
    {"cidade": "Teresina", "lat": -5.0892, "lon": -42.8019},
]

fim = date.today()
inicio = fim - timedelta(days=30)

registros = []

for c in cidades:
    url = (
        "https://api.open-meteo.com/v1/forecast"
        f"?latitude={c['lat']}&longitude={c['lon']}"
        "&daily=temperature_2m_max,temperature_2m_min,precipitation_sum,wind_speed_10m_max"
        f"&start_date={inicio}&end_date={fim}"
        "&timezone=America/Sao_Paulo"
    )

    resposta = requests.get(url).json()
    dias = resposta["daily"]["time"]

    for i, dia in enumerate(dias):
        registros.append(
            {
                "cidade": c["cidade"],
                "latitude": c["lat"],
                "longitude": c["lon"],
                "data": dia,
                "temp_max": resposta["daily"]["temperature_2m_max"][i],
                "temp_min": resposta["daily"]["temperature_2m_min"][i],
                "precipitacao": resposta["daily"]["precipitation_sum"][i],
                "vento_max": resposta["daily"]["wind_speed_10m_max"][i],
            }
        )

df = pd.DataFrame(registros)
df.to_csv("data/raw/clima_capitais_ne.csv", index=False)

print("Coleta finalizada. Arquivo salvo em data/raw/")
