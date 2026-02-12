from pydantic import BaseModel, ConfigDict
from typing import Optional

class NoteBase(BaseModel):
    content: str
    media_url: Optional[str] = None

class NoteCreate(NoteBase):
    pass

class NoteUpdate(BaseModel):
    content: Optional[str] = None
    media_url: Optional[str] = None

class Note(NoteBase):
    id: int

    model_config = ConfigDict(from_attributes=True)
