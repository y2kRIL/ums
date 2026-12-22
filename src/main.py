'''
Entrypoint for the application.
'''

# PYTHON IMPORTS

# FAST API IMPORTS
from fastapi import FastAPI

# THIRD-PARTY IMPORTS

# INTERNAL IMPORTS
from src.api.v1.user_routers import router as user_router
from src.api.v1.learn_routers import router as learn_router

app = FastAPI(
    title="UMS",
    summary="User Management System",
    description="This is a User Management System API built using FastAPI. It provides endpoints for managing user data, including creating, retrieving, updating, and deleting user records.",
    version="1.0.0",
    contact={
        "name": "Vissu A",
        "email": "viswanadh.adapala.25@outlook.com"
    },
    license_info={

    }
)

app.include_router(user_router, prefix="/api/user/v1", tags=["User Management"])
app.include_router(learn_router, prefix="/api/learn/v1", tags=["Learning Management"])
