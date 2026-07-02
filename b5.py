from fastapi import FastAPI,HTTPException
from pydantic import BaseModel,Field,EmailStr
from typing import Optional
from uuid import uuid4

class StudentSchemaRequest(BaseModel):
    full_name: str = Field(...,min_length=3,json_schema_extra={"example": "Nguyễn Minh Hiếu"})
    email: EmailStr
    age: int = Field(...,ge=15,le=60,json_schema_extra={"example": 20})
    course: str = Field(...,min_length=2,json_schema_extra={"example": "IT"})
    phone: str = Field( pattern=r'^(0|\+84)(3|5|7|8|9)\d{8,9}$')
    note: str | None = Field(max_length=200)

class StudentData(BaseModel):
    id: str
    full_name: str
    email: EmailStr
    age: int
    phone: str
    course: str
    note: str | None

class StudentSchemaResponse(BaseModel):
    message: str 
    data: StudentData

students = []
app = FastAPI()

@app.post("/students/register",response_model= StudentSchemaResponse)
def register_students(student: StudentSchemaRequest):
    for s in students:
        if s["email"] == student.email:
            raise HTTPException(
                status_code=400,
                detail="Email đã tồn tại"
            )

        if s["phone"] == student.phone:
            raise HTTPException(
                status_code=400,
                detail="Số điện thoại đã tồn tại"
            )
    
    data = student.model_dump()
    data['id'] = str(uuid4())
    students.append(data)

    return {
        "message": "Đăng ký học viên thành công",
        "data": {
            "id": data["id"],
            "full_name": data["full_name"],
            "email": data["email"],
            "age": data["age"],
            "phone": data["phone"],
            "note": data["note"],
            "course": data["course"]
        }
    }