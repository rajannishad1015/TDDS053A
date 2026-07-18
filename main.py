from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import Optional


app = FastAPI()


students = {}
class Student(BaseModel):
    id: int = Field(...,ge=0)
    name: str = Field(..., min_length=3, max_length=50)
    age: int = Field(..., gt=18, le=60)
    course: Optional[str] = None

#Create 
@app.post("/students",
          tags=["Create Student"],
          response_model=Student,
          status_code=status.HTTP_201_CREATED
)
def create_student(student: Student):
    if student.id in students:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Student Already"
        )
    students[student.id] = student
    return student

#Read
@app.get("/students",
         response_model=list[Student],
         tags=["Get All Student"]
)
def get_student():
    return list(students.values())

#Read Specific
@app.get("/students/{id}",response_model=Student, tags=["Get Specific Student"])
def get_specific_student(id:int):
    if id not in students:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Student Doesn't Exists"
        )
    return student[id]


#Update
@app.put("/students/{id}",
            tags=["Update Student"],
            response_model=Student
)
def update_student(id:int, updated_student:Student):
    if id not in students:
        raise HTTPException(
            status_code=404,
            detail="Student Not Found"
        )

    updated_student.id = id
    stdents[id] = updated_student
    return {
        "message":"Student Updated SuccessFully",
        "data":updated_student
    }

@app.delete("/students/{id}", tags=["Delete Student"])
def delete_student(id:int):
    if id not in students:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,
                            detail="Student Not Found"
        )

    deleted_student = students.pop(id)
    return {
        "message":"Deleted Successfully",
        "deletd_student":deleted_student
    }
    
    
