from fastapi import FastAPI,HTTPException,Depends
from pydantic import BaseModel
from typing import List,Annotated
import models
from database import engine,session_local
from sqlalchemy.orm import Session
from schemas import QuestionBase,ChoiceBase,QuestionResponse,ChoiceResponse
app = FastAPI()
models.Base.metadata.create_all(bind=engine)

def get_db():
    db = session_local()
    try:
        yield db
    finally:
        db.close()

db_dependency = Annotated[Session,Depends(get_db)]

@app.post("/questions/", response_model=QuestionResponse)
def create_question(question: QuestionBase, db: db_dependency):

    db_question = models.Question(question=question.question)
    db.add(db_question)
    db.commit()
    db.refresh(db_question)

    for choice in question.choices:
        db_choice = models.Choice(
            choice=choice.choice,
            is_correct=choice.is_correct,
            question_id=db_question.id
        )
        db.add(db_choice)

    db.commit()
    db.refresh(db_question)

    return db_question

@app.get("/questions/", response_model=List[QuestionResponse])
def get_questions(db: db_dependency):
    return db.query(models.Question).all()

@app.get("/questions/{question_id}", response_model=QuestionResponse)
def get_question(question_id: int, db: db_dependency):

    question = db.query(models.Question).filter(
        models.Question.id == question_id
    ).first()

    if not question:
        raise HTTPException(status_code=404, detail="Question not found")

    return question

@app.put("/questions/{question_id}", response_model=QuestionResponse)
def update_question(question_id: int, data: QuestionBase, db: db_dependency):

    question = db.query(models.Question).filter(
        models.Question.id == question_id
    ).first()

    if not question:
        raise HTTPException(status_code=404, detail="Question not found")

    question.question = data.question

    db.query(models.Choice).filter(
        models.Choice.question_id == question_id
    ).delete()

    for choice in data.choices:
        db.add(models.Choice(
            choice=choice.choice,
            is_correct=choice.is_correct,
            question_id=question_id
        ))

    db.commit()
    db.refresh(question)

    return question

@app.delete("/questions/{question_id}")
def delete_question(question_id: int, db: db_dependency):

    question = db.query(models.Question).filter(
        models.Question.id == question_id
    ).first()

    if not question:
        raise HTTPException(status_code=404, detail="Question not found")

    db.delete(question)
    db.commit()

    return {"message": "Question deleted"}