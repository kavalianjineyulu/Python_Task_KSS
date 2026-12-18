
from fastapi import FastAPI, HTTPException, Depends
from pydantic import BaseModel
from sqlalchemy import create_engine, Column, Integer, String, Float
from sqlalchemy.orm import declarative_base, sessionmaker, Session

# --------------------------------------------------
# 1. Create FastAPI Application
# --------------------------------------------------

app = FastAPI()

# --------------------------------------------------
# 2. MySQL Database Connection
# --------------------------------------------------

DATABASE_URL = "mysql+pymysql://root:root@localhost:3306/student_db"

engine = create_engine(DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)

Base = declarative_base()

# --------------------------------------------------
# 3. Database Table Model
# --------------------------------------------------

class StudentDB(Base):

    __tablename__ = "students"

    id = Column(Integer, primary_key=True, index=True, autoincrement=True)
    name = Column(String(100), nullable=False)
    age = Column(Integer, nullable=False)
    course = Column(String(100), nullable=False)
    marks = Column(Float, nullable=False)


# Create database table automatically
Base.metadata.create_all(bind=engine)

# --------------------------------------------------
# 4. Pydantic Model
# --------------------------------------------------

class Student(BaseModel):

    name: str
    age: int
    course: str
    marks: float


# --------------------------------------------------
# 5. Database Dependency
# --------------------------------------------------

def get_db():

    db = SessionLocal()

    try:
        yield db

    finally:
        db.close()


# --------------------------------------------------
# 6. Home API
# --------------------------------------------------

@app.get("/")
def home():

    return {
        "message": "Student Management System with MySQL"
    }


# --------------------------------------------------
# 7. CREATE - Add Student
# --------------------------------------------------

@app.post("/students")
def add_student(student: Student, db: Session = Depends(get_db)):

    new_student = StudentDB(
        name=student.name,
        age=student.age,
        course=student.course,
        marks=student.marks
    )

    db.add(new_student)
    db.commit()
    db.refresh(new_student)

    return {
        "message": "Student added successfully",
        "data": {
            "id": new_student.id,
            "name": new_student.name,
            "age": new_student.age,
            "course": new_student.course,
            "marks": new_student.marks
        }
    }


# --------------------------------------------------
# 8. READ - Get All Students
# --------------------------------------------------

@app.get("/students")
def get_all_students(db: Session = Depends(get_db)):

    students = db.query(StudentDB).all()

    return {
        "count": len(students),
        "students": students
    }


# --------------------------------------------------
# 9. READ - Get Student By ID
# --------------------------------------------------

@app.get("/students/{id}")
def get_student(id: int, db: Session = Depends(get_db)):

    student = db.query(StudentDB).filter(
        StudentDB.id == id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return student


# --------------------------------------------------
# 10. UPDATE - Update Student
# --------------------------------------------------

@app.put("/students/{id}")
def update_student(
    id: int,
    updated_student: Student,
    db: Session = Depends(get_db)
):

    student = db.query(StudentDB).filter(
        StudentDB.id == id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    student.name = updated_student.name
    student.age = updated_student.age
    student.course = updated_student.course
    student.marks = updated_student.marks

    db.commit()
    db.refresh(student)

    return {
        "message": "Student updated successfully",
        "data": student
    }


# --------------------------------------------------
# 11. DELETE - Delete Student
# --------------------------------------------------

@app.delete("/students/{id}")
def delete_student(id: int, db: Session = Depends(get_db)):

    student = db.query(StudentDB).filter(
        StudentDB.id == id
    ).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    db.delete(student)
    db.commit()

    return {
        "message": "Student deleted successfully"
    }
