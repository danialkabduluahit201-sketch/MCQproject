from pydantic import BaseModel
from typing import List,Annotated

class ChoiceBase(BaseModel):
    choice: str
    is_correct: bool

class QuestionBase(BaseModel):
    question: str
    choices: List[ChoiceBase]

class ChoiceResponse(ChoiceBase):
    id: int

    class Config:
        from_attributes = True

class QuestionResponse(QuestionBase):
    id: int
    choices: List[ChoiceResponse]

    class Config:
        from_attributes = True

