s1 = "cat"
s2 = "act"
sort_s1=sorted(set(s1))
sort_s2=sorted(set(s2))
if sort_s1==sort_s2:
    print("is anagram")
else:
    print("is not anagram")
print(sort_s2)
print(sort_s2)

# s1 = "python"
# s2 = "typhon"
# flag="is anagram"
# if len(set(s1))!=len(set(s2)):
#     flag="is not anagram"
# for ch in s1:
#     if ch not in s2:
#         flag="is not anagram"
# print(flag)
