from fastapi import FastAPI
from app.api import router as dest_router

app = FastAPI(title="Travel Wishlist API - EX1")
app.include_router(dest_router)
