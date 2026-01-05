num1=int(input("num1 "))
num2=int(input("num2 "))
try:
    result=num1/num2
    print(result)
except Exception as e:
    num2=int(input("num2 "))
    result=num1/num2
    print(result)
finally:
    print("sending text message.......")
    print("sending email")