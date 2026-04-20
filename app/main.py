from contextlib import asynccontextmanager
from fastapi import FastAPI

from app.db import init_db
from app.github_webhooks import router as github_router

from dotenv import load_dotenv

load_dotenv()

@asynccontextmanager
async def lifespan(app: FastAPI):
    init_db()
    yield

app = FastAPI(lifespan=lifespan, title='webhooks')

app.include_router(github_router)