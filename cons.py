class student:
    def __init__(self,name,grade):
        self.name = name
        self.grade = grade
    def intoduction(self):
        print("Hi  I am a student")

    def details(self):
        print("I am studing",self.grade)
        print("My name is",self.name)

ob1 = student("Rithin",9)
ob1.intoduction()
ob1.details()

ob2 = student("aahana","my teacher")
ob2.intoduction()
ob2.details()