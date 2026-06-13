

from fastapi import FastAPI
from Database.database import engine, Base
import Database.models as models  # noqa: F401 — must import so SQLAlchemy sees the tables

from routers import auth  # signup / login routes

# Auto-create all tables in PostgreSQL (if they don't already exist)
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="Microservices API",
    description="FastAPI + PostgreSQL Microservices Backend",
    version="1.0.0"
)

# ── Routers ───────────────────────────────────
app.include_router(auth.router)   # /auth/register


# ── Base Routes ───────────────────────────────
@app.get("/", tags=["Health"])
def root():
    return {"message": "FastAPI + PostgreSQL is running 🚀"}

@app.get("/health", tags=["Health"])
def health_check():
    return {"status": "ok", "database": "connected"}
