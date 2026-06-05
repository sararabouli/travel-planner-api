import pymysql

from app.config import settings


def main():
    connection = pymysql.connect(
        host=settings.mysql_host,
        user=settings.mysql_user,
        password=settings.mysql_password,
        database=settings.mysql_database,
        port=settings.mysql_port,
    )
    print("Connexion MySQL réussie")
    connection.close()


if __name__ == "__main__":
    main()
