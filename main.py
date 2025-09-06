class person:
    def __init__(self,name,email):
        self.name=name
        self.email=email
    def display(self):
        print(f"Name: {self.name}\nEmail: {self.email}")
class student(person):
    def __init__(self,name,email,grade,student_id):
        super().__init__(name,email)
        self.grade=grade
        self.student_id=student_id     
    def display(self):
        super().display()
        print(f"Grade: {self.grade}\nStudent_id: {self.student_id}")           

class teacher(person):
    def __init__(self,name,email,subject,teacher_id):
        super().__init__(name,email)
        self.subject=subject
        self.teacher_id=teacher_id     
    def display(self):
        super().display()
        print(f"Subject: {self.subject}\nTeacher_id: {self.teacher_id}")           
    
def register():
    people=[]
    student1=student("Deborah","deborahog@gmail.com",14,"JHC456")
    people.append(student1)

    teacher1=("Mr Bonface","bonface@yahoo.com","Python","Coding678")  
    people.append(teacher1)

    for person in people:
        print("\n----Persons Info----")
        person.display()
register()              