arr=[1,5,7,9,12,15,16,19,20]
odd=[]
even=[]
oddcount=0
evencount=0
for num in arr:
    if num%2==0:
        odd.append(num)
        oddcount+=1
    elif num%2!=0:
        even.append(num)
        evencount+=1
print(even)
print(odd)
print(oddcount)
print(evencount)