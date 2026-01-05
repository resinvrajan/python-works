class Mobile:
    title:str
    price:int
    brand:str
    features:str
    def __init__(self,title,price,brand,features):
        self.brand=brand
        self.title=title
        self.price=price
        self.features=features
    def display(self):
        print(f"title {self.title} price {self.price} brand {self.brand} features {self.features}")
    
oppo_instance=Mobile("android",15000,"oppo","calling")
redmi_instance=Mobile("android",10000,"redmi","calling")
i_phone_instance=Mobile("i phone",50000,"i_phone","calling")
oppo_instance.display()
redmi_instance.display()
i_phone_instance.display()