from fastapi import FastAPI
from src.utils.db import Base, engine
from src.users.router import user_routes
from fastapi.middleware.cors import CORSMiddleware 


Base.metadata.create_all(engine)


app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=[
        "http://127.0.0.1:5500",
        "http://localhost:5500",
        "https://flowworkkanban.netlify.app/"
    ],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"]
)

app.include_router(user_routes)