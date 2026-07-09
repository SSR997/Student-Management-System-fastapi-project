from fastapi import FastAPI
from database import Sessionloacal,engine
from fastapi import Depends
from  pydantic import BaseModel
from sqlalchemy.orm import Session
from databasemodels import Base,Student as dbstudent
Base.metadata.create_all(bind=engine)
class Student(BaseModel):
    rollno:int
    name:str
    year:int
    cgpa:float
def getdb():
    db=Sessionloacal()
    try:
        yield db
    finally:
       db.close()
app=FastAPI()
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # for learning
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/students/")
def get_students(db :Session =Depends(getdb)):
    db_students=db.query(dbstudent).all()
    if db_students:
        return db_students
    else:
        return "no students in the university"
@app.get("/students/{rollno}")
def get_students(rollno:int ,db :Session =Depends(getdb)):
    db_students=db.query(dbstudent).filter(dbstudent.rollno==rollno).first()
    if db_students:
        return db_students
    else:
        return "no students in the university"
@app.post("/students/")
def addstudent(student:Student,db :Session =Depends(getdb)):
          db.add(dbstudent(**(student.model_dump())))
          db.commit()
@app.put("/updatestudent/{rollno}")
def updatestudent(rollno:int,student:Student,db :Session =Depends(getdb)):
     db_students=db.query(dbstudent).filter(dbstudent.rollno==rollno).first()
     if db_students:
          db_students.rollno=student.rollno
          db_students.name=student.name
          db_students.year=student.year
          db_students.cgpa=student.cgpa
          db.commit()
     else:
          return "student not found"
@app.delete("/students/{rollno}")
def delstudent(rollno:int,db :Session =Depends(getdb)):
  db_students=db.query(dbstudent).filter(dbstudent.rollno==rollno).first()
  if db_students:
      db.delete(db_students)
      db.commit()
  else:
      return "student not found in university"
