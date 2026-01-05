#Q1

def emi(amount,tenure,rate):
    rate=rate/(12*100)
    tenure=tenure*12
    monthly_emi=(amount*rate*(1+rate)**tenure)/((1+rate)**tenure-1)
    return round(monthly_emi)
print(emi(100000,5,12.8))

#Q2

def factorial(n):
    fact = 1
    for i in range(1,n+1):
        fact = fact * i
    return fact
print(factorial(8))

#Q3

def comon_divisor(n):
    for i in range(1,n+1):
        if (n%i==0):
            print(i)
comon_divisor(8)

#Q4

def gcd_function(n1,n2):
    small=min(n1,n2)
    gcd=1
    for i in range(1,small+1):
        if n1%i==0 and n2%i==0:
            gcd=i
    return gcd
print(gcd_function(12,24))

#Q5

def prime(n):
    for i in range(2,n):
      return False  if (n%i==0) else True
print(prime(5))