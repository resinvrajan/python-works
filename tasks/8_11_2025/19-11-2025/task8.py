# 8. Flatten a nested list using comprehension.
#  Sample Input: [[1,2], [3,4], [5,6]]
#  Sample Output: [1,2,3,4,5,6]

numbers=[[1,2], [3,4], [5,6]]
result=[j for i in numbers for j in i]
print(result)