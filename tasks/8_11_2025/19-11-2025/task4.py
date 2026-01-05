#  4. Extract unique vowels used in a word using set comprehension.
#  Sample Input: "communication"
#  Sample Output: {'o', 'u', 'a', 'i'}
word="communication"
vowels="aeiou"
result={ch for ch in word if ch in vowels}
print(result)