from sqlalchemy import Column, Integer, String, ForeignKey,Boolean
from sqlalchemy.orm import relationship
from database import Base


class Choice(Base):
    __tablename__ = 'choices'
    id = Column(Integer, primary_key=True,index=True)
    is_correct = Column(Boolean,default=False)
    question_id = Column(Integer, ForeignKey('questions.id'))

class Question(Base):
    __tablename__ = 'questions'
    id = Column(Integer, primary_key=True,index=True)
    question = Column(String,index=True)


