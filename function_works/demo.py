def say_hi():
    print("HAI")
say_hi()

def say_hello(name):
    print("hello",name)
say_hello("resin")

def min_two(n1,n2):
    if n1<n2:
        return n1
    else:
        return n2
print(min_two(10,5))

def min_1(n1,n2):
    return n1 if n1<n2 else n2
print(min_1(12,34))

def max_1(n1,n2):
    return n1 if n1>n2 else n2
print(max_1(34,56))

def is_odd(n):
    return True if n%2!=0 else False
print(is_odd(54))

def last_digit_max(n1,n2):
    return n1 if n1%10>n2%10 else n2
print(last_digit_max(11,24))

def is_leap_year(n):
    return True if (n%100==0 and n%400==0) or (n%100!=0 and n%4==0) else False
print(is_leap_year(1900))

def bmi(hight_in_cm,weight_in_kg):
    hight_in_m=hight_in_cm/100
    result=weight_in_kg/(hight_in_m**2)
    return round(result)
print(bmi(172,72))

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
            








#perfect number

def is_perfect_number(number):
    sum=0
    for i in range(1,number):
        if number%i==0:
            sum+=i
    return sum==number
print(is_perfect_number(6))

    

def is_prime(number):
    flag=True
    for i in range (2,number):
        if number%i==0:
            flag=False
            break
    return flag
print(is_prime(9))