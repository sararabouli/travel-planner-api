from fastapi import FastAPI

from app.routers import users, auth, protected, plan


app = FastAPI(
    title="Travel Planner API",
    description="API de planification de voyage avec météo et activités.",
    version="0.1.0",
)


app.include_router(users.router)
app.include_router(auth.router)
app.include_router(protected.router)
app.include_router(plan.router)


@app.get("/")
def home():
    return {
        "message": "Travel Planner API fonctionne"
    }