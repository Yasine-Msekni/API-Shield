from pydantic import BaseModel, ConfigDict, Field

class NoteCreate(BaseModel):
    model_config =ConfigDict(extra="forbid")
    title: str = Field(min_length=1, max_length=200)
    content: str = Field(min_length=1)

class NoteResponse(BaseModel):
    id: int
    title: str
    content: str
    owner_id: int
    model_config = ConfigDict(from_attributes=True)

class NoteUpdate(BaseModel):
    model_config = ConfigDict(extra="forbid")
    title: str = Field(min_length=1, max_length=200)
    content: str = Field(min_length=1)