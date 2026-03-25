from manager import StudentManager
from student import Student

manager = StudentManager()

def menu():
  print("\n---Student Management System---")
  print("1. Add Student")
  print("2. List Students")
  print("3. Update Student")
  print("4. Delete Student")
  print("5. Exit")

while True:
  menu()
  choice = input("Choose option: (1,2,3,4,5): ")  

  if choice == "1":
    sid = input("Enter ID: ")
    name = input("Enter name: ")
    grade = input("Enter grade: ")
    manager.add_student(Student(sid, name, grade))

  elif choice == "2":
    manager.list_students()

  elif choice == "3":
    sid = input("Enter ID to update: ")
    name = input("New name (leave blank to skip): ")
    grade = input("New grade (leave blank to skip): ")  
    manager.update_student(sid,name or None , grade or None)

  elif choice == "4":
    sid = input("Enter ID to delete: ")
    manager.delete_student(sid)

  elif choice == "5":
    print("Goodbye! ")
    break
  else:
    print("Invalid input")    