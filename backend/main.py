from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

from database import engine, Base
from routers import auth, contests, submissions, results

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create database tables
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    yield

app = FastAPI(
    title="Proof of Skill Hackathon API",
    description="Backend API for the Proof of Skill Hackathon platform",
    version="0.1.0",
    lifespan=lifespan
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # TODO: Restrict in production
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(auth.router, prefix="/auth", tags=["auth"])
app.include_router(contests.router, prefix="/contests", tags=["contests"])
app.include_router(submissions.router, prefix="/submissions", tags=["submissions"])
app.include_router(results.router, prefix="/results", tags=["results"])

@app.get("/")
async def root():
    return {"message": "Proof of Skill Hackathon API"}