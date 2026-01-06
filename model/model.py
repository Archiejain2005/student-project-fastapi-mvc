from pydantic import BaseModel

class Student(BaseModel):
    Name: str
    MobileNumber: str
    Address: str
    City: str
