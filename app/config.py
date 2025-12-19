"""
Application configuration
"""
import os
from typing import Optional

# CORS settings
ALLOWED_ORIGINS = [
    "http://localhost:3000",
    "http://localhost:3001",
    "https://codestreetfinance.com",
    "https://www.codestreetfinance.com",
]

# Environment variables
API_ENV: Optional[str] = os.getenv("API_ENV", "development")
DEBUG: bool = API_ENV == "development"

