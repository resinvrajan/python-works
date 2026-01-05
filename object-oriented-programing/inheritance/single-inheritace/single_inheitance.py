class Person:
    name:str
    gender:str
    age:str
    def __init__(self,name,gender,age):
        self.name=name
        self.gender=gender
        self.age=age
    def display(self):
        print(f"name={self.name} age={self.age} gender={self.gender}")
    
class Student(Person):
    roll:int
    course:str
    def __init__(self, name, gender, age,roll,course):
        super().__init__(name, gender, age)
        self.roll=roll
        self.course=course
    def display(self):
        super().display()
        print(self.roll,self.course)
student_instance=Student("hari","m",12,21,"maths")
student_instance.display()
