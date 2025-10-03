from pydantic import BaseModel
from typing import List, Optional
from datetime import date

class DayForecast(BaseModel):
    date: date
    tMin: Optional[float]
    tMax: Optional[float]
    precipProb: Optional[float]
    windDir: Optional[str]   
    weatherType: Optional[int]
    windClass: Optional[int]

class ForecastResponse(BaseModel):
    provider: str
    localId: int
    updatedAt: str
    forecast: List[DayForecast]
