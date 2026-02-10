from fastapi import FastAPI, Request
from fastapi.responses import JSONResponse
from fastapi.middleware.cors import CORSMiddleware
from app.api import router as dest_router
from app.deps import get_repo
from app.repositories.destinations_repo import InMemoryDestinationRepository
from app.api_favorites import router as fav_router


app = FastAPI(title="Travel Wishlist API - EX1")

# CORS - restrict to localhost frontend by default
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.exception_handler(Exception)
async def generic_exception_handler(request: Request, exc: Exception):
    # Generic catch-all that returns a 500 with a simple payload
    return JSONResponse(
        status_code=500,
        content={"detail": "Internal Server Error"}
    )

@app.on_event("startup")
def seed_data():
    repo = get_repo()
    if isinstance(repo, InMemoryDestinationRepository):
        # Only seed if repository is empty
        if len(repo.list_destinations()) == 0:
            repo.create_destination({
                "name": "Kyoto",
                "country": "Japan",
                "category": "culture",
                "estimated_cost": 2500,
                "priority": 1,
                "visited": False,
                "notes": "Temple tour + Gion.",
                "favourite": False
            })
            repo.create_destination({
                "name": "Reykjavik",
                "country": "Iceland",
                "category": "nature",
                "estimated_cost": 3200,
                "priority": 2,
                "visited": False,
                "notes": "Northern lights.",
                "favourite": False
            })
            repo.create_destination({
                "name": "Paris",
                "country": "Prance",
                "category": "culture",
                "estimated_cost": 500,
                "priority": 2,
                "visited": False,
                "notes": "Eiffel tower tour",
                "favourite": True
            })

app.include_router(dest_router)
app.include_router(fav_router)
