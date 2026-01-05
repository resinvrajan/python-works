arr=[3,4,5,6,7,8]
cubes=[num**3 for num in arr]
print(cubes)
evens=[num for num in arr if num%2==0]
odds=[num for num in arr if num%2!=0]
print(evens)
print(odds)
num_gt_five=[num for num in arr if num>5]
print(num_gt_five)