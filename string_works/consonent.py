# def consonent(word):
#     count=0
#     vowels="aeiou"
#     digit="0123456789"
#     for ch in word.casefold(): 
#         if ch not in vowels and ch not in digit:
#             count+=1
#     return count
# print(consonent("helooo1123444"))

# or

def consonent(word):
    count=0
    vowels="aeiou"
    for ch in word.casefold(): 
        if ch not in vowels and ch.isalpha():
            count+=1
    return count
print(consonent("helooo1123444"))

