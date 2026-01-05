p=int(input("enter the value "))
r=float(input("enter the intrest "))
r=r/(12*100) #change year interest into monthly interest
n=int(input("enter the year"))
n=n*12 #change year to month
emi=(p*r*(1+r)**n)/((1+r)**n-1)
print("emi amount =",emi)