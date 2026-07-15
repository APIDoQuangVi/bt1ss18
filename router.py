from fastapi import APIRouter
from fastapi import Depends
from fastapi import status

from sqlalchemy.orm import Session

from database import get_db

from schemas import EnrollmentCreate
from schemas import EnrollmentResponse
from schemas import StudentCourseResponse

from service import create_enrollment
from service import get_student_courses

router = APIRouter()


@router.post(
    "/enrollments",
    response_model=EnrollmentResponse,
    status_code=status.HTTP_201_CREATED
)
def enroll(
    data: EnrollmentCreate,
    db: Session = Depends(get_db)
):
    return create_enrollment(data, db)


@router.get(
    "/students/{student_id}/courses",
    response_model=StudentCourseResponse
)
def student_courses(
    student_id: int,
    db: Session = Depends(get_db)
):
    return get_student_courses(student_id, db)