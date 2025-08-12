from flask import Blueprint, jsonify, request
from fastapi import HTTPException
from flask import Blueprint, request, jsonify
from .models import db, Student, Grade
from pydantic import BaseModel 


main = Blueprint('main', __name__)

class StudentSchema(BaseModel):
    name: str

def create_student(student: StudentSchema):
    pass
@main.route('/students', methods=['POST'])
def add_student():
    data = request.get_json()
    student = Student(name=data['name'])
    db.session.add(student)
    db.session.commit()
    return jsonify({"message": "Student added", "id": student.id})

@main.route('/students', methods=['GET'])
def list_students():
    students = Student.query.all()
    return jsonify([{"id": s.id, "name": s.name} for s in students])

@main.put("/students/{student_id}")
def update_student(student_id: int, student: Student, db: Session = Depends(get_db)):
    db_student = db.query(Student).filter(Student.id == student_id).first()
    if not db_student:
        raise HTTPException(status_code=404, detail="Student not found")

    if student.name:
        db_student.name = student.name
    if student.email:
        db_student.email = student.email

    db.commit()
    db.refresh(db_student)
    return db_student

@main.route('/grades', methods=['POST'])
def add_grade():
    data = request.get_json()
    grade = Grade(student_id=data['student_id'], course=data['course'], grade=data['grade'])
    db.session.add(grade)
    db.session.commit()
    return jsonify({"message": "Grade added", "id": grade.id})

@main.route('/grades/<int:student_id>', methods=['GET'])
def get_grades(student_id):
    grades = Grade.query.filter_by(student_id=student_id).all()
    return jsonify([{"course": g.course, "grade": g.grade} for g in grades])

@main.route('/grades/<int:grade_id>', methods=['PUT'])
def update_grade(grade_id):
    data = request.get_json()
    grade = Grade.query.get_or_404(grade_id)
    grade.grade = data.get('grade', grade.grade)
    db.session.commit()
    return jsonify({"message": "Grade updated"})

