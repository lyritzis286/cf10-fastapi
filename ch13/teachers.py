from enum import StrEnum
from fastapi import FastAPI

app = FastAPI(title = "TeacherAPI")

teachers = {
    "123456": {
        "name": "Maria",
        "email": "maria@gmail.com",
        "city": "athens"
    },

    "789123" : {
        "name": "George",
        "email": "george@gmail.com",
        "city": "patra"
    }
}

class Role(StrEnum):
    teacher =  "teacher"
    employee = "employee"

@app.get("/teachers/count")
def count_teachers():
    return {"count": len(teachers)}

@app.get("/teachers/{city}")
def get_teacher(city: str) -> dict:
    for teacher in teachers:
        if teachers[teacher]["city"] == city:
            return teachers[teacher]
    return {}

@app.get("/teachers")
def list_teachers(
        limit: int = 1,
) -> list[dict]:
    result = list(teachers.values())
    return result

@app.get("/users/{role}")
def list_by_role(role: Role) -> dict:
    return  {"role": role}