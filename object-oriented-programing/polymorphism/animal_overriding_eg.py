class Animal:
    def __init__(self,name):
        self.name=name
        
    def sound(self):
        print(self.name,"sound")
class Dog(Animal):
    def __init__(self, name):
        super().__init__(name)
    def sound(self):
        print(self.name,"bow")
class Cat(Animal):
    def __init__(self, name):
        super().__init__(name)
    def sound(self):
        print(self.name,"meow")
cat_instance=Cat("persian cat")
dog_instance=Dog("german")
cat_instance.sound()
dog_instance.sound()


    

