from app.database import SessionLocal
from app.models.activity import Activity


def main():
    db = SessionLocal()

    activities = db.query(Activity).all()

    print("Nombre total d'activités :", len(activities))

    for activity in activities:
        print(activity.city, "-", activity.name)

    db.close()


if __name__ == "__main__":
    main()