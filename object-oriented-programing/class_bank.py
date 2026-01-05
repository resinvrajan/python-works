class Bank:
    acc_num:int
    name:str
    acc_type:str
    balance:int
    def create_acc(self,acc_num,name,acc_type,balance):
        self.acc_num=acc_num
        self.name=name
        self.acc_type=acc_type
        self.balance=balance

    def deposit(self,amount):
        self.balance+=amount
        print(f"your account {self.acc_num} credited with {amount} youe avilable balance is {self.balance}")
    def withdraw(self,amount):
        if amount<self.balance:
        
            self.balance-=amount
            print(f"your account {self.acc_num} debited with {amount} youe avilable balance is {self.balance}")
        else:
            print("transaction failed insufficient balance")

    def get_balance(self):
        print(f"hai {self.name} your account balance is {self.balance}")
acc_1=Bank()
acc_1.create_acc(555,"resin","savings",10000)
acc_1.deposit(10000)
acc_1.withdraw(5000)
acc_1.get_balance()