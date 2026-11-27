from contextlib import asynccontextmanager
from fastapi import FastAPI, Request
from api import router as api_router

@asynccontextmanager
async def lifespan(app: FastAPI):
	print("Server is Up!")
	yield

app = FastAPI(
	title="Chess Checker",
	lifespan=lifespan
	)

app.include_router(api_router, prefix="/api")