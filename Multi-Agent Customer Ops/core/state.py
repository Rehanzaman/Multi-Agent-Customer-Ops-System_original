from pydantic import BaseModel
from typing import List, Dict, Any

class Message(BaseModel):
    role: str
    content: str

class State(BaseModel):
    user_id: str
    messages: List[Message]
    context: Dict[str, Any] = {}
    final_response: str = ""