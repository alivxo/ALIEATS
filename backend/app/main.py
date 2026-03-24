from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from contextlib import asynccontextmanager
import os

from app.config import get_settings
from app.database import create_tables
from app.routers import auth, users, restaurants, cart, orders, maps

settings = get_settings()


@asynccontextmanager
async def lifespan(app: FastAPI):
    try:
        create_tables()
        print("[OK] Database tables ready")
    except Exception as e:
        print(f"[WARN] Database not available: {e}")
        print("   API will start but database endpoints will fail.")
        print("   Set USE_SQLITE=true in .env for local dev.")
    yield


app = FastAPI(
    title="AliEATS API",
    version="1.0.0",
    description="Food delivery platform API",
    lifespan=lifespan,
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Serve local avatars in development
os.makedirs("/tmp/avatars", exist_ok=True)
try:
    app.mount("/static/avatars", StaticFiles(directory="/tmp/avatars"), name="avatars")
except Exception:
    pass

PREFIX = "/api/v1"
app.include_router(auth.router, prefix=PREFIX)
app.include_router(users.router, prefix=PREFIX)
app.include_router(restaurants.router, prefix=PREFIX)
app.include_router(cart.router, prefix=PREFIX)
app.include_router(orders.router, prefix=PREFIX)
app.include_router(maps.router, prefix=PREFIX)


@app.get("/")
def root():
    return {"message": "AliEATS API is running", "docs": "/docs"}


@app.get("/health")
def health():
    return {"status": "ok"}
