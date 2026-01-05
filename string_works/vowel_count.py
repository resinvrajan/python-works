# def vowel_count(word):
#     count=0
#     for ch in word.casefold:
#         if ch=="a" or ch=="e" or ch=="i" or ch=="o" or ch=="u":
#             count=count+1
#     return count
# print(vowel_count("helloo"))

                                         # or

def vowel_count(word):
    count=0
    vowels="aeiou"
    for ch in word.casefold():
        if ch in vowels:
            count+=1
    return count
print(vowel_count("HELO"))