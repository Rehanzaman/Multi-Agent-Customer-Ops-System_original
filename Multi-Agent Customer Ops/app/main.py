from fastapi import FastAPI
from core.state import State, Message
from app.router import Router

from fastapi import FastAPI
from app.router import router

app = FastAPI()

app.include_router(router)

from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def home():
    return {"message": "API is working 🚀"}

app = FastAPI()
router = Router()

@app.post("/chat")
def chat(user_id: str, message: str):

    state = State(
        user_id=user_id,
        messages=[Message(role="user", content=message)]
    )

    result = router.route(state)

    return {
        "response": result.final_response,
        "context": result.context
    }