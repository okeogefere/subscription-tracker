from fastapi import FastAPI
from app.routers import users
app = FastAPI(
    title="Subscription Tracker API",
    description="A backend API for managing recurring subscriptions",
    version="1.0.0",
)
app.include_router(
    users.router
)


@app.get("/")
def home():
    return {
        "message": "Welcome to the Subscription Tracker API!"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }