
students = []

def add_student(data):
    students.append(data)
    return data

def get_students():
    return students

def get_student(studentid):
    for s in students:
        if s["studentid"] == studentid:
            return s
    return None

def update_student(studentid, data):
    for s in students:
        if s["studentid"] == studentid:
            s.update(data)
            return s
    return None

def delete_student(studentid):
    for s in students:
        if s["studentid"] == studentid:
            students.remove(s)
            return True
    return False

def get_pass_students():
    return [s for s in students if s["marks"] >= 35]

def get_topper():
    if len(students) == 0:
        return None
    return max(students, key=lambda s: s["marks"])

def get_student_by_rollno(rollno):
    for s in students:
        if s["rollno"] == rollno:
            return s
    return None
