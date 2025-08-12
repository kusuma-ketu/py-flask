from flask import Blueprint, jsonify, request

main = Blueprint('main', __name__)
from flask import Blueprint, request, jsonify
from .models import db, Student, Grade

main = Blueprint('main', __name__)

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

