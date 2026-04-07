from fastapi import APIRouter

main_router = APIRouter()

@main_router.get("/init")
def initialize_database():
    return {"message": "Database Initialized!"}
from .auth import auth_router
main_router.include_router(auth_router)

from .pokemon import pokemon_router
main_router.include_router(pokemon_router)