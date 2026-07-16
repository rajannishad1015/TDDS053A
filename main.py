from fastapi import FastAPI, HTTPException, status 
from pydantic import BaseModel 

app = FastAPI()


students = [] 

class Student(BaseModel):
    id: int
    name: str
    age: int
    course: str



@app.post("/student", tags=["Create Student"])
def create_student(student:Student):
    students.append(student)
    return {
        "message": "student created Successfully",
        "data":students
    }


@app.get("/student", tags=["Retrive All Student"])
def get_student():
    return students

@app.get("/student/{id}", tags=["Retrive Student By ID"])
def get_student_by_id(id:int):
    for student in students:
        if student.id == id:
            return student


@app.put("/student/{id}", tags=["Update Student"])
def update_student(id:int, updated_student:Student):
    for index, student in enumerate(students):
        if student.id == id:
            students[index] = updated_student
            return {
                "message":"Updated Successfully",
                "data":updated_student
            }

@app.delete("/student/{id}", tags=["Delete Student"])
def delete_student(id:int):
    for index, student in enumerate(students):
        if student.id == id:
            students.pop(index)
            return {
                "message":"Deleted Successfully"
            }
    return {
        "message":"Student not Found"
    }