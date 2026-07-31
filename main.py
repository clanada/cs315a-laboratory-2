# Import the FastAPI class from the fastapi module
from fastapi import FastAPI

# Use the FastAPI class to create an instance of the FastAPI application
app = FastAPI()

class BattleMaster:
  def __init__():
    # something
  def startBattle():
    # something
  def takeTurn():

class Player:
  def __init__(self, name: str, health: float, maxHealth: float, ammo: int, maxAmmo: int, turnsCompleted: int):
    self.name = name
    self.health = 100.0
    self.maxHealth = 125.0
    self.ammo = 6
    self.maxAmmo = 6
    self.turnsCompleted = 0

  def attack(target: float):
    target.health -= 25.0

studentList = ["Bob", "Joe", "Elliot", "Brandon", "Bill Clinton"]

# HTTP GET query into the FastAPI server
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