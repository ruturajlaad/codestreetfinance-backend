"""
Magic Formula API routes
"""
from fastapi import APIRouter, HTTPException
from typing import List, Dict
import logging

from app.services.magic_formula import calculate_magic_formula

logger = logging.getLogger(__name__)

router = APIRouter(prefix="/magic-formula", tags=["magic-formula"])


@router.get("/", response_model=List[Dict])
async def get_magic_formula():
    """
    Calculate and return Magic Formula rankings for Nifty 50 stocks.
    
    Returns:
        List of stock data with Magic Formula rankings
    """
    try:
        results = calculate_magic_formula()
        return results
    except Exception as e:
        logger.error(f"Error calculating Magic Formula: {str(e)}")
        raise HTTPException(status_code=500, detail=f"Error calculating Magic Formula: {str(e)}")

