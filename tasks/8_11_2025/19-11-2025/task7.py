
def fact(i):
    fact=1
    for j in range(1,i+1):
        fact=fact*j
    return fact

result={i:fact(i) for i in range(1,11)}
print(result)