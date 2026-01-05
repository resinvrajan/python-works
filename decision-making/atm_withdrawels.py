pin=int(input("enter the PIN "))
pin1=1234
balance=10000
if pin==pin1:
    amount=int(input("enter the withdrawal amount "))
    if amount<=balance:
        print("withdrawal successfull ")
    else:
        print("insufficent balance")
else:
    print("incorrect PIN")