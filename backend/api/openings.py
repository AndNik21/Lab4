from fastapi import APIRouter

router = APIRouter(prefix="/openings", tags=["openings"])

@router.get("/{opening}")
async def get_opening(opening: str):
	return {"opening": opening}