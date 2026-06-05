from sqlalchemy import text

from app.database import engine


with engine.connect() as connection:
    result = connection.execute(text("SELECT DATABASE();"))
    database_name = result.scalar()

print("Connexion SQLAlchemy réussie")
print("Base utilisée :", database_name)