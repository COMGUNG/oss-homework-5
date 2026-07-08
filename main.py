from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import json
import os

app = FastAPI()
FILE_NAME = "courses.json"


class Course(BaseModel):
    course_name: str
    year: str
    semester: str
    grade: str

#JSON 파일 읽기
def read_courses_from_file():
    if not os.path.exists(FILE_NAME):
        return []
    with open(FILE_NAME, "r", encoding="utf-8") as f:
        return json.load(f)

#JSON 파일 쓰기
def write_courses_to_file(data):
    with open(FILE_NAME, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

#GET 
@app.get("/courses")
def get_courses():
    courses = read_courses_from_file()
    return courses

#POST 
@app.post("/courses")
def add_course(course: Course):
    
    courses = read_courses_from_file()
    
    
    new_course = course.dict()
    courses.append(new_course)
    
    
    write_courses_to_file(courses)
    
    return {"message": "새로운 과목이 성공적으로 추가", "data": new_course}