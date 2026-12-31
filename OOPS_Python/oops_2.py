class Students:
    def __init__(self, fullname):
        self.name = fullname

    def hello(self):
        print("hello", self.name)

ss1 = Students("karan")
ss1.hello()

class Student:
    @staticmethod 
    # decorator
    def college():
        print("ABC College")

Student.college()
s1 = Student()
s1.college()
