class Car:
    name:str
    color:str
    price:int
    brand:str
    def set_car(self,name,color,price,brand):
        self.name=name
        self.color=color
        self.price=price
        self.brand=brand
    def display(self):
        print("name=",self.name)
        print("color=",self.color)
        print("price=",self.price)
        print("brand=",self.brand)
car_instance1=Car()
car_instance1.set_car("swift","red",800000,"maruthi")
car_instance1.display()