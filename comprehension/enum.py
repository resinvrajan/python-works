lst=[2,3,4,5]
# for inde,num in enumerate(lst):
#     print(num**inde)

for index,num in enumerate(lst,1):
    print(num+index)

arr=[12,22,23,24]
result={num:num**index for index,num in enumerate(arr,1)}
print(result)