
from fastapi import APIRouter
from pydantic import BaseModel
from typing import Optional
from controller import controller

router = APIRouter()

class Student(BaseModel):
    studentid: int
    name: str
    rollno: int
    course: str
    semester: int
    marks: float

class StudentUpdate(BaseModel):
    name: Optional[str] = None
    rollno: Optional[int] = None
    course: Optional[str] = None
    semester: Optional[int] = None
    marks: Optional[float] = None

@router.post("/add")
def add(data: Student):
    return controller.add_student(data)

@router.get("/students")
def get():
    return controller.get_students()

@router.get("/student/{studentid}")
def get_one(studentid: int):
    return controller.get_student(studentid)

@router.put("/update/{studentid}")
def update(studentid: int, data: StudentUpdate):
    return controller.update_student(studentid, data)

@router.delete("/delete/{studentid}")
def delete(studentid: int):
    return controller.delete_student(studentid)

@router.get("/pass")
def passed():
    return controller.get_pass_students()

@router.get("/topper")
def topper():
    return controller.get_topper()
