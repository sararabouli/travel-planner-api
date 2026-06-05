from pydantic import BaseModel


class PlanRequest(BaseModel):
    city: str


class WeatherResponse(BaseModel):
    temperature: float
    conditions: str


class ActivityResponse(BaseModel):
    name: str
    description: str


class PlanResponse(BaseModel):
    city: str
    weather: WeatherResponse
    travel_score: int
    recommendation: str
    activities: list[ActivityResponse]