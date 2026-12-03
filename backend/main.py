from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from api import router as api_router

import httpx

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

app.include_router(api_router, prefix="/api")