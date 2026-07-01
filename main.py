from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field


class RegistrationSchema(BaseModel):
    student_id: int = Field(...)
    course_id: int = Field(...)


students = [
    {"id": 1, "name": "Nguyen Van A"},
    {"id": 2, "name": "Tran Thi B"},
    {"id": 3, "name": "Le Van C"},
]
courses = [
    {"id": 1, "name": "FastAPI Basic", "capacity": 2},
    {"id": 2, "name": "Python OOP", "capacity": 2},
]
registrations = [
    {"id": 1, "student_id": 1, "course_id": 1},
    {"id": 2, "student_id": 2, "course_id": 1},
]


app = FastAPI()


@app.post("/registrations")
def create_registrations(student: RegistrationSchema):
    student_duplicate = next(
        (
            stu
            for stu in registrations
            if stu["student_id"] == student.student_id
            and stu["course_id"] == student.course_id
        ),
        None,
    )

    if student_duplicate:
        raise HTTPException(
            status_code=409, detail="Student already registered this course"
        )

    count = sum(
    1 for reg in registrations
    if reg["course_id"] == student.course_id
)

    courses_capacity = next(
        (
            course
            for course in range(len(courses))
            if courses[course]["id"] == student.course_id
            and count >= courses[course]["capacity"]
        ),
        None,
    )

    if courses_capacity:
        raise HTTPException(status_code=401, detail="Course is full")

    if student_duplicate is None and courses_capacity is None:
        new_registrations = {
            "student_id": student.student_id,
            "course_id": student.course_id,
        }

        registrations.append(new_registrations)
        return {"status code": 201, "data": new_registrations}