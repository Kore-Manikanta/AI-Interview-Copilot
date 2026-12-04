from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from backend.skill_questions import skill_questions
from database.database import engine, SessionLocal
from database.models import Base, User
from database.schemas import UserCreate, UserLogin
from backend.auth import (
    hash_password,
    verify_password
)

Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="AI Interview Copilot",
    version="1.0"
)
from database.schemas import (
    UserCreate,
    UserLogin,
    AnswerRequest
)

from backend.ml.evaluator import evaluate_answer
from database.models import (
    User,
    InterviewResult
)

from database.schemas import (
    UserCreate,
    UserLogin,
    AnswerRequest,
    InterviewResultCreate
)
from fastapi.responses import FileResponse
from backend.report_generator import generate_report
from fastapi import UploadFile
from backend.resume_parser import extract_text
from backend.question_generator import generate_questions
from backend.skill_questions import skill_questions


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.get("/")
def home():
    return {"message": "AI Interview Copilot API Running"}


@app.get("/health")
def health():
    return {"status": "healthy"}


@app.post("/register")
def register_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_user:
        return {
            "message": "Email already registered"
        }

    new_user = User(
        username=user.username,
        email=user.email,
        password=hash_password(user.password)
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User registered successfully"
    }
@app.get("/test")
def test():
    return {"message": "test route working"}

@app.post("/login")
def login_user(
    user: UserLogin,
    db: Session = Depends(get_db)
):

    existing_user = db.query(User).filter(
        User.email == user.email
    ).first()

    if not existing_user:
        return {
            "message": "User not found"
        }

    if not verify_password(
        user.password,
        existing_user.password
    ):
        return {
            "message": "Invalid password"
        }

    return {
        "message": "Login successful",
        "username": existing_user.username
    }

@app.get("/interview/{role}")
def get_questions(role: str):

    if role not in questions:
        return {"message": "Role not found"}

    return questions[role]

@app.post("/evaluate")
def evaluate(request: AnswerRequest):

    score = evaluate_answer(
        request.user_answer,
        request.expected_answer
    )

    return {
        "score": score
    }
@app.post("/save-result")
def save_result(
    result: InterviewResultCreate,
    db: Session = Depends(get_db)
):

    interview_result = InterviewResult(
        role=result.role,
        score=result.score
    )

    db.add(interview_result)

    db.commit()

    return {
        "message": "Result Saved"
    }

@app.get("/results")
def get_results(
    db: Session = Depends(get_db)
):
    results = db.query(
        InterviewResult
    ).all()

    return results

@app.get("/download-report/{role}/{score}")
def download_report(
    role: str,
    score: float
):

    file_path = generate_report(
        role,
        score
    )

    return FileResponse(
        path=file_path,
        filename="Interview_Report.pdf",
        media_type="application/pdf"
    )

@app.post("/upload-resume")
async def upload_resume(
    file: UploadFile
):

    text = extract_text(
        file.file
    )

    return {
        "resume_text": text[:2000]
    }

@app.post("/resume-questions")
async def resume_questions(
    file: UploadFile
):

    text = extract_text(
        file.file
    )

    skills = extract_skills(text)

    questions = generate_questions(
        skills
    )

    return {
        "skills": skills,
        "questions": questions
    }