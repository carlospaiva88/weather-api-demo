from fastapi import FastAPI, HTTPException, Query
from ipma_client import fetch_ipma_daily
from ipma_mapper import map_ipma_to_forecast
from models import ForecastResponse
from typing import Optional
from locations import resolve_localid_by_names, list_locations, find_location_by_localid


app = FastAPI(title="Weather API Demo")

# ping teste
@app.get("/ping")
def ping():
    return {"message": "pong"}

# endpoint cru 
@app.get("/forecast/raw")
def forecast_raw(localId: int):
    try:
        data = fetch_ipma_daily(localId)
    except Exception as e:
        raise HTTPException(status_code=502, detail=str(e))
    return data


# endpoint já mapeado
@app.get("/forecast", response_model=ForecastResponse)
def forecast(
    localId: Optional[int] = Query(None),
    district: Optional[str] = Query(None),
    locality: Optional[str] = Query(None)
    ):
    
    # se localId fornecido, usa diretamente
    if localId is None:
        # tenta resolver por distrito + localida
        if not (district or locality):
            raise HTTPException(status_code=400, detail="localId ir district+locality required")
        resolved = resolve_localid_by_names(district, locality)
        if resolved is None:
            raise HTTPException(status_code=404, detail="localidade nao encontrada")
        localId = resolved

    try:
        raw = fetch_ipma_daily(localId)
        mapped = map_ipma_to_forecast(raw)
    except Exception as e:
        raise HTTPException(status_code=502, detail=str(e))
    return mapped


@app.get("/locations")
def locations(limit: int = Query(100, ge=1), offset: int = Query(0, ge=0)):
    """
    Lista locais suportadas, limit/offset para paginação simples.
    """
    try: 
        locs = list_locations(limit=limit, offset=offset)
    except Exception as e:
        raise HTTPException(status_code=502, detail=str(e))
    return {"count": len(locs), "items": locs}