#  10. Create a dictionary of character frequencies using comprehension.
#  Sample Input: "banana"
#  Sample Output: {'b':1, 'a':3, 'n':2}
word="banana"
result={i:word.count(i) for i in list(word)}
print(result)