from contextlib import asynccontextmanager
from fastapi import FastAPI
from app.routes.documents import router as documents_router
from app.routes.chat import router as chat_router

from fastapi.middleware.cors import CORSMiddleware

from app import state


@asynccontextmanager
async def lifespan(app: FastAPI):
    state.initialize()
    yield


app = FastAPI(
    title="IntelliDocs API",
    description="A RAG-powered document question-answering system",
    version="1.0.0",
    lifespan=lifespan
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(documents_router)

app.include_router(chat_router)


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "message": "IntelliDocs API is running"
    }
