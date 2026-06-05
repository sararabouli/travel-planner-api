from sqlalchemy.orm import Session

from app.services.activity_service import get_activities_for_city
from app.services.recommendation_service import calculate_travel_recommendation
from app.services.weather_service import get_current_weather


def create_travel_plan(city: str, db: Session) -> dict:
    weather = get_current_weather(city)
    activities = get_activities_for_city(city, db)

    recommendation_data = calculate_travel_recommendation(
        temperature=weather["temperature"],
        conditions=weather["conditions"],
    )

    return {
        "city": city,
        "weather": weather,
        "travel_score": recommendation_data["travel_score"],
        "recommendation": recommendation_data["recommendation"],
        "activities": activities,
    }