from pydantic import BaseModel


class UserCreate(BaseModel):
    username: str
    email: str
    password: str

class UserLogin(BaseModel):
    email: str
    password: str

class AnswerRequest(BaseModel):
    user_answer: str
    expected_answer: str

class InterviewResultCreate(BaseModel):
    role: str
    score: float
