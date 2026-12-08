from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from api import router as api_router

import httpx

from pathlib import Path
from fastapi.responses import FileResponse

@asynccontextmanager
async def lifespan(app: FastAPI):
	async with httpx.AsyncClient(timeout=10.0) as client:
		app.state.lichessClient = client
		print("Server is Up!")
		yield

app = FastAPI(
	title="Chess Checker",
	lifespan=lifespan
	)

FRONTEND_DIR = Path(__file__).resolve().parent.parent / "frontend"

@app.get("/", include_in_schema=False)
def home():
    return FileResponse(FRONTEND_DIR / "index.html", media_type="text/html")

@app.get("/research", include_in_schema=False)
def research():
    return FileResponse(FRONTEND_DIR / "research.html", media_type="text/html")


@app.get("/research/draw_probability.png", include_in_schema=False)
def research_chart():
    path = Path(__file__).resolve().with_name("draw_probability.png")
    return FileResponse(path, media_type="image/png")

app.include_router(api_router, prefix="/api")