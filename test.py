from pydantic import Field
from datetime import timezone
from typing import Optional
from typing import List
from datetime import datetime
from fastapi import FastAPI, HTTPException, status, Request
from pydantic import BaseModel

app = FastAPI()

id_counter = 2

courses_db = [
    {"id": 1, "course_name": "FastAPI Masterclass", "duration_hours": 32, "price": 1500000, "status": "active", "created_at": "2026-07-01T02:00:00Z"},
    {"id": 2, "course_name": "NextJS Next-Level", "duration_hours": 45, "price": 1800000, "status": "active", "created_at": "2026-07-01T03:15:00Z"}
]

class BaseDataResponse(BaseModel):
    id: int
    course_name: str
    duration_hours: int
    price: int
    status: str
    created_at: datetime

class BaseReponse(BaseModel):
    statusCode: int
    message: str
    data: Optional[any] = None
    error: Optional[str] = None
    timestamp: str
    path: str

class CourseCreateRequest(BaseModel):
    course_name: str = Field(..., min_length=5)
    duration_hours: int = Field(..., gt=0)
    price: int = Field(..., ge=0)

@app.get("/courses")
def course_query(request: Request, response_model = BaseReponse):
    return  {
        "statusCode": status.HTTP_200_OK,
        "message": "Lấy danh sách khóa học thành công!",
        "data": courses_db,
        "error": None,
        "timestamp": datetime.now(timezone.utc),
        "path": request.url.path
    }

@app.post("/courses", response_model=BaseModel, status_code=status.HTTP_201_CREATED)
def import_course(request: Request, payload: CourseCreateRequest):
    global id_counter

    for course in courses_db:
        if course["course_name"].lower() == payload.course_name.lower():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail={
                    "message": "Lỗi: Tên khóa học này đã tồn tại trong danh mục đào tạo!",
                }
            )