class Student:
  def __init__(self, student_id, name, grade):
    self.id = student_id
    self.name = name
    self.grade = grade

  def todict(self):
    return {
      "id" : self.id,
      "name" : self.name,
      "grade" : self.grade
    }  