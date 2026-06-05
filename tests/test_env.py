from app.config import settings


def main():
    print("MYSQL_HOST:", settings.mysql_host)
    print("MYSQL_USER:", settings.mysql_user)
    print("MYSQL_DATABASE:", settings.mysql_database)
    print("OPENWEATHER_API_KEY défini:", bool(settings.openweather_api_key))


if __name__ == "__main__":
    main()
