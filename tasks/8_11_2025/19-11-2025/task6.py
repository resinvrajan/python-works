#  6. Reverse each word in a list using comprehension.
#  Sample Input: ['python', 'django', 'react']
#  Sample Output: ['nohtyp', 'ognaid', 'tcaer']
words=['python', 'django', 'react']
result=[w[::-1] for w in words]
print(result)