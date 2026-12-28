import os

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from strawberry.fastapi import GraphQLRouter
from schema import schema

app = FastAPI()

# --- CONFIGURAÇÃO DO CORS (somente as origens listadas em CORS_ORIGINS) ---
origens = [o.strip() for o in os.getenv("CORS_ORIGINS", "http://localhost:4200").split(",") if o.strip()]

app.add_middleware(
    CORSMiddleware,
    allow_origins=origens,
    allow_credentials=True,
    allow_methods=["*"],  # Aceita GET, POST, OPTIONS, etc.
    allow_headers=["*"],  # Aceita qualquer cabeçalho
)

graphql_app = GraphQLRouter(schema)

app.include_router(graphql_app, prefix="/graphql")