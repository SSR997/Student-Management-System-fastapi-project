from sqlalchemy import Column,Integer,Float,String
from sqlalchemy.ext.declarative import declarative_base
Base=declarative_base()
class Student(Base):
    __tablename__="student"
    rollno=Column(Integer,primary_key=True,index=True)
    name=Column(String)
    year=Column(Integer)
    cgpa=Column(Float)