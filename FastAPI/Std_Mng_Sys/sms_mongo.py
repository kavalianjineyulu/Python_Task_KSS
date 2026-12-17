
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from mongoengine import (
    connect, Document, IntField,
    StringField, FloatField
)
import certifi
import os

# --------------------------------------------------
# 1. FastAPI Application
# --------------------------------------------------

app = FastAPI()

# --------------------------------------------------
# 2. MongoDB Atlas Connection
# --------------------------------------------------

MONGO_URL =  "mongodb+srv://kavalianjikavalianji_db_user:Anjineyulu@anji.7hh4g2b.mongodb.net/"
if not MONGO_URL:
    raise RuntimeError("Please set the MONGO_URL environment variable")

connect(
    host=MONGO_URL,
    tlsCAFile=certifi.where(),
    serverSelectionTimeoutMS=10000
)

# --------------------------------------------------
# 3. MongoDB Model
# --------------------------------------------------

class StudentDB(Document):

    id = IntField(primary_key=True)
    name = StringField(required=True)
    age = IntField(required=True)
    course = StringField(required=True)
    marks = FloatField(required=True)

    meta = {
        "collection": "students"
    }


# --------------------------------------------------
# 4. Pydantic Model
# --------------------------------------------------

class Student(BaseModel):

    name: str
    age: int
    course: str
    marks: float


# --------------------------------------------------
# 5. Home API
# --------------------------------------------------

@app.get("/")
def home():

    return {
        "message": "Student Management System"
    }


# --------------------------------------------------
# 6. CREATE STUDENT - POST
# --------------------------------------------------

@app.post("/students")
def create_student(student: Student):

    # Generate next student ID
    last_student = StudentDB.objects.order_by("-id").first()

    if last_student:
        new_id = last_student.id + 1
    else:
        new_id = 1

    new_student = StudentDB(
        id=new_id,
        name=student.name,
        age=student.age,
        course=student.course,
        marks=student.marks
    )

    new_student.save()

    return {
        "message": "Student added successfully",
        "id": new_id
    }


# --------------------------------------------------
# 7. GET ALL STUDENTS - GET
# --------------------------------------------------

@app.get("/students")
def get_all_students():

    students = StudentDB.objects()

    data = []

    for student in students:

        data.append({
            "id": student.id,
            "name": student.name,
            "age": student.age,
            "course": student.course,
            "marks": student.marks
        })

    return {
        "count": len(data),
        "data": data
    }


# --------------------------------------------------
# 8. GET STUDENT BY ID - GET
# --------------------------------------------------

@app.get("/students/{id}")
def get_student(id: int):

    student = StudentDB.objects(id=id).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    return {
        "id": student.id,
        "name": student.name,
        "age": student.age,
        "course": student.course,
        "marks": student.marks
    }


# --------------------------------------------------
# 9. UPDATE STUDENT - PUT
# --------------------------------------------------

@app.put("/students/{id}")
def update_student(id: int, updated: Student):

    student = StudentDB.objects(id=id).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    student.name = updated.name
    student.age = updated.age
    student.course = updated.course
    student.marks = updated.marks

    student.save()

    return {
        "message": "Student updated successfully"
    }


# --------------------------------------------------
# 10. DELETE STUDENT - DELETE
# --------------------------------------------------

@app.delete("/students/{id}")
def delete_student(id: int):

    student = StudentDB.objects(id=id).first()

    if not student:
        raise HTTPException(
            status_code=404,
            detail="Student not found"
        )

    student.delete()

    return {
        "message": "Student deleted successfully"
    }
