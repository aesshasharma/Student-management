
from model import model

def add_student(data):
    if model.get_student(data.studentid):
        return {"message": "Student ID Already Exists"}

    if model.get_student_by_rollno(data.rollno):
        return {"message": "Roll Number Already Exists"}

    model.add_student(data.model_dump())
    return {"message": "Student Added Successfully"}

def get_students():
    return model.get_students()

def get_student(studentid):
    return model.get_student(studentid)

def update_student(studentid, data):
    return model.update_student(
        studentid,
        data.model_dump(exclude_unset=True)
    )

def delete_student(studentid):
    result = model.delete_student(studentid)

    if result:
        return {"message": "Student Deleted Successfully"}

    return {"message": "Student Not Found"}

def get_pass_students():
    return model.get_pass_students()

def get_topper():
    return model.get_topper()
