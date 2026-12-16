
from fastapi import FastAPI, HTTPException, Depends
from fastapi.security import OAuth2PasswordBearer
from pydantic import BaseModel
from jose import JWTError, jwt
from datetime import datetime, timedelta
from typing import List

app = FastAPI(title="Student and Todo Management API")

# ==================================
# JWT CONFIGURATION
# ==================================

SECRET_KEY = "mysecretkey"
ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE = timedelta(minutes=30)

oauth2_scheme = OAuth2PasswordBearer(tokenUrl="login")

# ==================================
# PYDANTIC MODELS
# ==================================

class Login(BaseModel):
    username: str
    password: str


class Student(BaseModel):
    id: int
    name: str
    age: int
    course: str
    marks: float


class StudentCreate(BaseModel):
    name: str
    age: int
    course: str
    marks: float


class Todo(BaseModel):
    id: int
    title: str
    completed: bool = False


# ==================================
# TEMPORARY STORAGE
# ==================================

students: List[Student] = []
todos: List[Todo] = []


# ==================================
# CREATE JWT TOKEN
# ==================================

def create_access_token(data: dict):
    to_encode = data.copy()

    expire = datetime.utcnow() + ACCESS_TOKEN_EXPIRE
    to_encode.update({"exp": expire})

    return jwt.encode(
        to_encode,
        SECRET_KEY,
        algorithm=ALGORITHM
    )


# ==================================
# VERIFY JWT TOKEN
# ==================================

def verify_token(token: str = Depends(oauth2_scheme)):
    try:
        payload = jwt.decode(
            token,
            SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        username = payload.get("sub")

        if username is None:
            raise HTTPException(
                status_code=401,
                detail="Invalid token"
            )

        return username

    except JWTError:
        raise HTTPException(
            status_code=401,
            detail="Token expired or invalid"
        )


# ==================================
# HOME API
# ==================================

@app.get("/")
def home():
    return {
        "message": "Welcome to Student and Todo Management API"
    }


# ==================================
# LOGIN API
# ==================================

@app.post("/login")
def login(user: Login):

    if user.username != "admin" or user.password != "admin123":
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    access_token = create_access_token(
        data={"sub": user.username}
    )

    return {
        "access_token": access_token,
        "token_type": "bearer",
        "expires_in": "30 minutes"
    }


# ==================================
# STUDENT MANAGEMENT SYSTEM
# ==================================

# 1. ADD STUDENT

@app.post("/students")
def add_student(
    student: StudentCreate,
    user: str = Depends(verify_token)
):

    new_id = max(
        [s.id for s in students],
        default=0
    ) + 1

    new_student = Student(
        id=new_id,
        name=student.name,
        age=student.age,
        course=student.course,
        marks=student.marks
    )

    students.append(new_student)

    return {
        "message": "Student added successfully"
    }


# 2. GET ALL STUDENTS

@app.get("/students")
def get_all_students(
    user: str = Depends(verify_token)
):

    return {
        "count": len(students),
        "data": students
    }


# 3. GET STUDENT BY ID

@app.get("/students/{id}")
def get_student(
    id: int,
    user: str = Depends(verify_token)
):

    for student in students:
        if student.id == id:
            return student

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# 4. UPDATE STUDENT

@app.put("/students/{id}")
def update_student(
    id: int,
    updated: StudentCreate,
    user: str = Depends(verify_token)
):

    for index, student in enumerate(students):

        if student.id == id:

            students[index] = Student(
                id=id,
                name=updated.name,
                age=updated.age,
                course=updated.course,
                marks=updated.marks
            )

            return {
                "message": "Student updated successfully",
                "data": students[index]
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# 5. DELETE STUDENT

@app.delete("/students/{id}")
def delete_student(
    id: int,
    user: str = Depends(verify_token)
):

    for index, student in enumerate(students):

        if student.id == id:

            students.pop(index)

            return {
                "message": "Student deleted successfully"
            }

    raise HTTPException(
        status_code=404,
        detail="Student not found"
    )


# ==================================
# TODO MANAGEMENT SYSTEM
# ==================================

# 1. CREATE TODO

@app.post("/todos")
def create_todo(
    todo: Todo,
    user: str = Depends(verify_token)
):

    for existing in todos:

        if existing.id == todo.id:
            raise HTTPException(
                status_code=400,
                detail="Todo ID already exists"
            )

    todos.append(todo)

    return {
        "message": "Todo created successfully",
        "data": todo
    }


# 2. GET ALL TODOS

@app.get("/todos")
def get_all_todos(
    user: str = Depends(verify_token)
):

    return {
        "count": len(todos),
        "data": todos
    }


# 3. GET TODO BY ID

@app.get("/todos/{todo_id}")
def get_todo(
    todo_id: int,
    user: str = Depends(verify_token)
):

    for todo in todos:

        if todo.id == todo_id:
            return todo

    raise HTTPException(
        status_code=404,
        detail="Todo not found"
    )


# 4. UPDATE TODO

@app.put("/todos/{todo_id}")
def update_todo(
    todo_id: int,
    updated: Todo,
    user: str = Depends(verify_token)
):

    for index, todo in enumerate(todos):

        if todo.id == todo_id:

            if updated.id != todo_id:
                raise HTTPException(
                    status_code=400,
                    detail="Todo ID cannot be changed"
                )

            todos[index] = updated

            return {
                "message": "Todo updated successfully",
                "data": updated
            }

    raise HTTPException(
        status_code=404,
        detail="Todo not found"
    )


# 5. DELETE TODO

@app.delete("/todos/{todo_id}")
def delete_todo(
    todo_id: int,
    user: str = Depends(verify_token)
):

    for index, todo in enumerate(todos):

        if todo.id == todo_id:

            deleted = todos.pop(index)

            return {
                "message": "Todo deleted successfully",
                "data": deleted
            }

    raise HTTPException(
        status_code=404,
        detail="Todo not found"
    )
