class Employee:
    id:int
    department:str
    salery:int
    def __init__(self,id,department,salery):
        self.id=id
        self.department=department
        self.salery=salery
    def display(self):
        print(f"id={self.id} department={self.department} salery={self.salery}")
class Developer(Employee):
    programming_language:str
    framework:str
    def __init__(self,id,department,salery,pl,fr):
        super().__init__(id,department,salery)
        self.programming_language=pl
        self.framework=fr
    def display(self):
        super().display()
        print(self.programming_language,self.framework)
employee_instance=Developer(12,"computer",50000,"python","mvs")
employee_instance.display()
    
    