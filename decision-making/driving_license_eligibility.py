age=int(input("enter the age "))
if age>=18:
    pass_or_not=input("if you test passed answer with yes or no ")
    pas="yes"
    notpas="no"
    if pass_or_not==pas:
        print("licence aproved")
    elif pass_or_not==notpas:
        print("test not cleared")
    else:
        print("not a valid answer")
else:
    print("not eligable due to age")