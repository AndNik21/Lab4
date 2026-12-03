from fastapi import APIRouter, HTTPException, Request
from services import lichess, opening_catalog as service

from config import settings
from datetime import date, timedelta
from typing import Literal

from pathlib import Path
from fastapi.responses import FileResponse

router = APIRouter(prefix="/openings", tags=["openings"])

@router.get("/{opening}")
async def get_opening(opening: str, request: Request, speed: Literal["rapid", "blitz"] = "rapid"):
	pgn = service.loadMoves(opening)
	print("PGN " + pgn)

	if pgn is None:
		raise HTTPException(status_code=404, detail="Дебют не найден")

	today = date.today()
	first_day_this_month = date.today().replace(day=1)
	last_day_previous_month = first_day_this_month - timedelta(days=1)
	first_day_previous_month = last_day_previous_month.replace(day=1)

	last_day_target_month = first_day_previous_month - timedelta(days=1)
	month = last_day_target_month.strftime("%Y-%m")

	stats = await lichess.getOpeningStats(
		pgn=pgn, month=month, speeds=speed, token=settings.LICHESS_TOKEN, client=request.app.state.lichessClient
	)

	return {"stats": stats, "speed": speed, "month": month}