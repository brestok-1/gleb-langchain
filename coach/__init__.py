from fastapi.middleware.cors import CORSMiddleware
from fastapi import FastAPI, Request, HTTPException


def create_app() -> FastAPI:
    app = FastAPI()

    from coach.api.chat import chat_router
    app.include_router(chat_router, tags=["chat"])

    from coach.api.agent import agent_router
    app.include_router(agent_router, tags=["agent"])




    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_methods=["*"],
        allow_headers=["*"],
    )

    @app.get("/")
    async def read_root():
        return {"report": "Hello world!"}

    return app
