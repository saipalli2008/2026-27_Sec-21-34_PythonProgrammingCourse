class Person:
    def __init__(self, name):
        self.name = name

    def show(self):
        print("Name:", self.name)

class Student(Person):
    def __init__(self, name, course):
        Person.__init__(self, name)
        self.course = course

    def show_course(self):
        
        print("Course:", self.course)

s = Student("sai", "cyber")
s.show()
s.show_course()

