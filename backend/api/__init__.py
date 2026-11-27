from fastapi import APIRouter

from .openings import router as opening_router

router = APIRouter()
router.include_router(opening_router)