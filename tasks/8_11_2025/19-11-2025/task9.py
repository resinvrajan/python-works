#  9. Get squares of odd numbers but store them as strings.
#  Sample Input: [1,2,3,4,5]
#  Sample Output: ['1','9','25']
numbers=[1,2,3,4,5]
result=[str(i**2) for i in numbers if i%2!=0]
print(result)