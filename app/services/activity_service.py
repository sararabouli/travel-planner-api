from sqlalchemy.orm import Session

from app.models.activity import Activity


def get_activities_for_city(city: str, db: Session) -> list[dict]:
    activities = (
        db.query(Activity)
        .filter(Activity.city == city)
        .limit(3)
        .all()
    )

    if activities:
        return [
            {
                "name": activity.name,
                "description": activity.description,
            }
            for activity in activities
        ]

    return [
        {
            "name": "Explorer le centre-ville",
            "description": "Découvrir les rues principales, les monuments et l’ambiance locale.",
        },
        {
            "name": "Visiter un musée local",
            "description": "En apprendre plus sur l’histoire et la culture de la ville.",
        },
        {
            "name": "Goûter la cuisine locale",
            "description": "Découvrir les spécialités culinaires de la région.",
        },
    ]