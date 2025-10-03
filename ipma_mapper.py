from typing import Dict
from models import ForecastResponse, DayForecast

def map_ipma_to_forecast(json_data: Dict) -> ForecastResponse:
    forecast = []
    for entry in json_data["data"]:
        forecast.append(DayForecast(
            date=entry["forecastDate"],
            tMin=float(entry["tMin"]) if entry["tMin"] else None,
            tMax=float(entry["tMax"]) if entry["tMax"] else None,
            precipProb=float(entry["precipitaProb"]) if entry["precipitaProb"] else None,
            windDir=entry.get("predWindDir"),   # nome correto
            weatherType=entry.get("idWeatherType"),
            windClass=entry.get("classWindSpeed"),
        ))

    return ForecastResponse(
        provider=json_data.get("owner", "IPMA"),
        localId=json_data["globalIdLocal"],
        updatedAt=json_data["dataUpdate"],
        forecast=forecast
    )
