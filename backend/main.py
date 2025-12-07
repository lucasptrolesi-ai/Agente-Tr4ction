from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
import os

from api.agent import router as agent_router
from api.admin import router as admin_router
from api.auth import router as auth_router
from api.startups import router as startups_router
from api.templates import router as templates_router

app = FastAPI(
    title="TR4CTION Agent Backend",
    version="1.0.0",
    description="Backend TR4CTION Agent com RAG + OpenAI.",
)

# CORS - configuração para produção
allowed_origins = os.getenv(
    "ALLOWED_ORIGINS",
    "http://localhost:5500,http://127.0.0.1:5500,http://localhost:5501,http://127.0.0.1:5501"
).split(",")

app.add_middleware(
    CORSMiddleware,
    allow_origins=allowed_origins,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(agent_router)
app.include_router(admin_router)
app.include_router(auth_router)
app.include_router(startups_router)
app.include_router(templates_router)
