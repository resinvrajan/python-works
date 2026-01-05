numbers=[2,4,5,10,13,14,13,11,7,9,7]
lis=[]
for n in numbers:
    if n==2:
        lis.append(n)
        continue    
    for i in range(2,int(n**0.5)+1):
        if n%i==0:
            break
    else:
        lis.append(n)       
print(lis)
new=[]
recursive_prime=[]
for n1 in lis:
    if n1 in new:
        recursive_prime.append(n1)
    else:
        new.append(n1)
print(recursive_prime)

        
