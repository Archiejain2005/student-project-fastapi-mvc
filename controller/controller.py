from model.model import Student

temp = {}

def create_student(id: int, student: Student):
    temp[id] = student
    return student

def get_student(id: int):
    return temp.get(id)

def update_student(id: int, student: Student):
    if id not in temp:
        return None
    temp[id] = student
    return student

def delete_student(id: int):
    if id not in temp:
        return None
    return temp.pop(id)
