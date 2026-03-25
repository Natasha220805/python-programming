import json
from student import Student

class StudentManager:
  def __init__(self, filename="data.json"):
    self.filename = filename
    self.students = self.load_students()

  def load_students(self):
    try:
      with open(self.filename , "r") as f :
        data = json.load(f)
        return [Student(**s) for s in data]
    except:
      return []


  def save_students(self):
    with open(self.filename, "w") as f:
      json.dump([s.todict() for s in self.students], f , indent=4)

  def add_student(self, student):
    if any(s.id == student.id for s in self.students):
      print("ERROR: ID already exists!")
      return
    self.students.append(student)
    self.save_students()

  def list_students(self):
    if not self.students:
      print("Np students found")
      return

    for s in self.students:
      print(f"ID: {s.id} | Name: {s.name} | Grade : {s.grade}")

  def delete_student(self, student_id):
    self.students = [s for s in self.students if s.id != student_id]
    self.save_students()

  def update_student(self, student_id, name=None, grade=None):
    for s in self.students:
      if s.id == student_id:
        if name:
          s.name = name
        if grade:
          s.grade = grade
        self.save_students()
        return
    print("Student is not found!")      
      

