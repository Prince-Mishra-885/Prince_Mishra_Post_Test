'''Q2. Create an Inheritance program using School System: 
• Class Person → walk(), talk() 
• Class Teacher(Person) → teach() 
• Class Student(Person) → study() 
Create objects of Teacher and Student, call all methods including inherited ones.'''


class Person:
    def walk(self):
        print("Walking")

    def talk(self):
        print("Talking")

class Teacher(Person):
    def teach(self):
        print("Teaching")

class Student(Person):
    def study(self):
        print("Studying")


teach = Teacher()
teach.walk()
teach.talk()
teach.teach()


stu = Student()
stu.walk()
stu.talk()
stu.study()