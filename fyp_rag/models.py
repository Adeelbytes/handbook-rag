from pydantic import BaseModel

class Chunk(BaseModel):
    id: int
    text: str
    page: int
    section_hint: str | None