from fastapi import APIRouter
from model.model import Student
from controller.controller import (
    create_student,
    get_student,
    update_student,
    delete_student
)

router = APIRouter()

@router.get("/")
def hello():
    return "Hello World! Welcome to FastAPI."

@router.post("/student/{id}")
def student_data(id: int, student: Student):
    return create_student(id, student)

@router.put("/student/{id}")
def update_data(id: int, student: Student):
    result = update_student(id, student)
    if not result:
        return {"Error": "Student not found"}
    return result

@router.delete("/student/{id}")
def delete_data(id: int):
    result = delete_student(id)
    if not result:
        return {"Error": "Student not found"}
    return {"Message": "Student deleted successfully"}
