'''
Entrypoint for the application.
'''

# PYTHON IMPORTS

# FAST API IMPORTS
from fastapi import FastAPI

# THIRD-PARTY IMPORTS

# INTERNAL IMPORTS
from src.api.v1.user_routes import router as user_router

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

app.include_router(user_router, prefix="/api/v1", tags=["User Management"])
