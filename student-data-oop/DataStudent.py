class StudentData:

  def __init__(self, name, student_id, major):
    self.name = name
    self.student_id = student_id
    self.major = major

  def tampilkan_data():

    student_data = []

    while True:
      name = input("Input Name : ")
      student_id = input("Input Student Id : ")
      major = input("Input Major : ")

      with open('data.txt', 'w') as file:
        student = StudentData(name, student_id, major)
        student_data.append(student)


      if input("Wanna Add Data? [y/n] ") != "y":
        break