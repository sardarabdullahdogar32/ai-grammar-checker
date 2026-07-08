from fastapi import FastAPI
from routers.grammar import router as grammar_router

app = FastAPI()

app.include_router(grammar_router)
