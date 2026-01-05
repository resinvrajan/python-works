num=int(input("enter num "))
while(num!=0):
    last_digit=num%10
    s=last_digit**2
    print(s)
    num=num//10