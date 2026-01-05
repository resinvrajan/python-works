def sum_of_numbers(limit):
   
    if limit==1:
        return 1
    
    
    return limit+sum_of_numbers(limit-1)
print(sum_of_numbers(5))

# working
"""
sum_of_numbers(5)
5+sum_of_numbers(4)=>5+10=>15
4+sum_of_numbers(3)=>4+6=>10
3+sum_of_numbers(2)=>3+3=>6
2+sum_of_numbers(1)=>2+1=>3
sum_of_numbers(1)=>1
"""

def factorial(num):
    if num==0:
        return 1
    return num*factorial(num-1)
print(factorial(5))


# working
"""
factorial(5)
5*factorial(4)=>5*24=>120
4*factorial(3)=>4*6=>24
3*factorial(2)=>3*2=>6
2*factorial(1)=>2*1=>2
factorial(1)=>1
"""

def sum_of_digit(num):
    if num==0:
        return 0
    
    return num%10+sum_of_digit(num//10)


print(sum_of_digit(456))


def product_of_digit(num):
    if num==0:
        return 1
    return num%10*product_of_digit(num//10)
print(product_of_digit(123))

def reverse_num(num):
    if num==0:
        return ""
    return str(num%10)+str(reverse_num(num//10))
print(reverse_num(560))