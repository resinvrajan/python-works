#  5. Build a list of tuples (number, cube) for numbers divisible by 3 from 1–30.
#  Sample Output: [(3, 27), (6, 216), ..., (30, 27000)]


result=[(i,i**3) for i in range(1,31) if i%3==0]
print(result)