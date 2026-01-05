mark=int(input("enter the mark out of 100 "))
if mark>100:
    print ("invalid")
elif mark>=90:
    print("distinction")
elif mark>=40:
    print("pass")
else:
    print("fail")