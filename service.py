from fastapi import HTTPException
from sqlalchemy.orm import Session

from models import Student
from models import Course
from models import Enrollment


def create_enrollment(data, db: Session):

    student = db.query(Student).filter(
        Student.id == data.student_id
    ).first()

    if not student:
        raise HTTPException(404, "Student not found")

    course = db.query(Course).filter(
        Course.id == data.course_id
    ).first()

    if not course:
        raise HTTPException(404, "Course not found")

    if student.status != "ACTIVE":
        raise HTTPException(400, "Student is inactive")

    if course.status != "OPEN":
        raise HTTPException(400, "Course is closed")

    enrolled = db.query(Enrollment).filter(
        Enrollment.student_id == data.student_id,
        Enrollment.course_id == data.course_id
    ).first()

    if enrolled:
        raise HTTPException(400, "Student already enrolled")

    total = db.query(Enrollment).filter(
        Enrollment.course_id == data.course_id
    ).count()

    if total >= course.max_students:
        raise HTTPException(400, "Course is full")

    new_enrollment = Enrollment(
        student_id=data.student_id,
        course_id=data.course_id
    )

    db.add(new_enrollment)
    db.commit()
    db.refresh(new_enrollment)

    return new_enrollment


def get_student_courses(student_id, db: Session):

    student = db.query(Student).filter(
        Student.id == student_id
    ).first()

    if not student:
        raise HTTPException(404, "Student not found")

    courses = []

    for enrollment in student.enrollments:
        courses.append({
            "id": enrollment.course.id,
            "name": enrollment.course.name
        })

    return {
        "student_id": student.id,
        "full_name": student.full_name,
        "courses": courses
    }