from datetime import datetime

from pydantic import BaseModel


class ChatMessage(BaseModel):
    role: str
    content: str


class ChatTranscript(BaseModel):
    created_at: datetime
    messages: list[ChatMessage]
    total_input_tokens: int
    total_output_tokens: int