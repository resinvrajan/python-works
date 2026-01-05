lst=["10","20","hello","300","hai","4 00"]
numbers=[]
for el in lst:
    try:
        num=int(el)
        numbers.append(num)
    except Exception as e:
        continue
print(numbers)
print("max=",max(numbers))
print("min=",min(numbers))
print("sorted is",sorted(numbers))
print("sum is",sum(numbers))