import utils.http_session
import utils.transport
import utils.session
from fastapi import FastAPI
from config import close_db, init_db
from fastapi.middleware.cors import CORSMiddleware
from contextlib import asynccontextmanager

@asynccontextmanager
async def lifespan(app: FastAPI):
    await init_db()
    yield
    await close_db()
    

app = FastAPI(
  title="My FastAPI Application",
  description="This is a sample FastAPI application.",
  docs_url="/docs",
  lifespan=lifespan,
)

@app.get("/")
async def read_root():
    return {"message": "Hello, World!"}

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
