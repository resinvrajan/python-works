# 1. Create a list of squares for only even numbers from a given list.
#  Sample Input: [1, 2, 3, 4, 5, 6]
#  Sample Output: [4, 16, 36]
numbers=[1, 2, 3, 4, 5, 6]
result=[num**2 for num in numbers if num%2==0]
print(result)