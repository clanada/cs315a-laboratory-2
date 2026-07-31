# Import the FastAPI class from the fastapi module
from fastapi import FastAPI

# Use the FastAPI class to create an instance of the FastAPI application
app = FastAPI()

# Internal variable holding array of list of students
studentList = ["Bob", "Joe", "Elliot", "Brandon", "Bill Clinton"]

# HTTP methods
@app.get('/student/{studentID}')
async def getStudent(studentID: int):
    return {"message": studentList[studentID]}

@app.post('/student/{studentName}')
async def addStudent(studentName: str):
  studentList.append(studentName)
  return{"message": "Student successfully added."}

@app.put("/student/{studentID")
async def update_student(studentID: int, studentName: str):
    studentList[studentID] = studentName
    return {"message": "Student successfully updated"}

@app.delete("/student/{student_id}")
async def delete_student(studentID: int):
    del studentList[studentID]
    return {"message": "Student successfully deleted"}