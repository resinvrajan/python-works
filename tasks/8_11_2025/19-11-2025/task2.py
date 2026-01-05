# 2. Extract words longer than 5 characters from a sentence.
#  Sample Input: "Python programming is very interesting"
#  Sample Output: ['Python', 'programming', 'interesting']
words="Python programming is very interesting"
new=words.split(" ")
result=[w for w in new if len(w)>5]
print(result)
