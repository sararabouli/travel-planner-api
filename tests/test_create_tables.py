from app.database import Base, engine
from app.models.user import User
from app.models.activity import Activity


Base.metadata.create_all(bind=engine)

print("Tables créées avec succès")