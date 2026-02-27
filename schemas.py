from pydantic import BaseModel
from typing import List,Annotated

class ChoiceBase(BaseModel):
    choice: str
    is_correct: bool
class QuestionBase(BaseModel):
    question: str
    choices: List[ChoiceBase]
