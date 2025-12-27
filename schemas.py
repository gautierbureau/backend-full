from pydantic import BaseModel

class InputData(BaseModel):
    text: str
    bool1: bool
    bool2: bool
