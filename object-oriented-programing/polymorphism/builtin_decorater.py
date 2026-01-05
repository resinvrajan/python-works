class Person:
    name:str
    age:int
    gender:str
    def __init__(self,name,gender,age):
        self.name=name
        self.age=age
        self.gender=gender
    @property
    def get_gender(self):
        print(self.gender)
    @property
    def get_age(self):
        print(self.age)

person_instance1=Person("hari","m",23)
person_instance1.get_age
person_instance1.get_gender
        