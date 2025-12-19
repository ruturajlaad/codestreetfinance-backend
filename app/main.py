"""
FastAPI main application
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import logging

from app.config import ALLOWED_ORIGINS, DEBUG
from app.routes.magic_formula import router as magic_formula_router
from app.services.linkedin_cache import get_cached_linkedin_posts

from app.data.linkedin_urls import LINKEDIN_POST_URLS

# ⭐ Import scheduler
from app.services.scheduler import start_scheduler   # <-- IMPORTANT


# Configure logging
logging.basicConfig(
    level=logging.INFO if not DEBUG else logging.DEBUG,
    format='%(asctime)s - %(name)s - %(levelname)s - %(message)s'
)
logger = logging.getLogger(__name__)


app = FastAPI(
    title="CodeStreet Finance API",
    description="Backend API for CodeStreet Finance",
    version="1.0.0",
    docs_url="/docs" if DEBUG else None,
    redoc_url="/redoc" if DEBUG else None,
)

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=ALLOWED_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Include routers
app.include_router(magic_formula_router)


# ⭐⭐⭐ FASTAPI EVENT – START SCHEDULER WHEN SERVER STARTS ⭐⭐⭐
@app.on_event("startup")
def startup_event():
    logger.info("🚀 Starting background scheduler for Magic Formula...")
    start_scheduler()
    logger.info("✅ Scheduler started successfully.")


@app.get("/")
async def root():
    return {"message": "CodeStreet Finance API", "version": "1.0.0"}


@app.get("/health")
async def health():
    return {"status": "healthy"}


@app.get("/posts")
async def get_posts():
    """Return cached LinkedIn posts instantly."""
    return get_cached_linkedin_posts()
