from fastapi import APIRouter, HTTPException, Request
from services import lichess, opening_catalog as service

from config import settings

router = APIRouter(prefix="/openings", tags=["openings"])

@router.get("/{opening}")
async def get_opening(opening: str, request: Request):
	pgn = service.loadMoves(opening)

	if pgn is None:
		raise HTTPException(status_code=404, detail="Дебют не найден")

	stats = await lichess.getOpeningStats(
		pgn=pgn, speeds="rapid", month="2026-10", token=settings.LICHESS_TOKEN, client=request.app.state.lichessClient
	)

	return {"stats": stats}