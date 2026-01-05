num=int(input("enter numm"))
even=0
odd=0
for i in range(1,num+1):
    if i%2==0:
        even=even+1
    else:
        odd=odd+1
print("odd count=",odd,"even count=",even)