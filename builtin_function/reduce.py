from functools import reduce
lst=[10,20,30,40,50,60,70,80,90,100]
max_num=reduce(lambda n1,n2:n1 if n1>n2 else n2,lst)
min_num=reduce(lambda n1,n2:n1 if n1<n2 else n2,lst)
product=reduce(lambda n1,n2:n1*n2,lst)
print(max_num)
print(min_num)
print(product)