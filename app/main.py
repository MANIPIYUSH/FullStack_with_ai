from fastapi import FastAPI

from database import engine
from database import Base

from models.auth_user import AuthUser
from models.user import User
from routers.auth import router as auth_router
from routers.profile import router as profile_router
from routers.users import router as user_router

app = FastAPI()


@app.get("/")
def root():
    return {
        "message": "API is running",
        "docs": "/docs",
        "users": "/users/ (requires JWT)",
        "auth_register": "/auth/register",
        "auth_login": "/auth/login",
        "profile": "/profile",
    }


Base.metadata.create_all(bind=engine)

app.include_router(
    user_router,
    prefix="/users",
    tags=["Users"],
)

app.include_router(
    auth_router,
    prefix="/auth",
    tags=["Auth"],
)

app.include_router(
    profile_router,
    tags=["Profile"],
)