num1=int(input("enter num1 "))
num2=int(input("enter num2 "))
small=0
i=1
if num1<num2:
    small=num1
else:
    small=num2
while(i<=small):
    if num1%i==0 and num2%i==0:
            print(i)
    i+=1
