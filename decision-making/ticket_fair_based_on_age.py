age=int(input("enter the age "))
if age>60:
    print("Your ticket fare is ₹15")
elif age in range(19,61):
    print("Your ticket fare is ₹20")
elif age in range(5,19):
    print("Your ticket fare is ₹10")
elif age<5:
    print("Your ticket fare is Free")
