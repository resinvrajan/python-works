# def is_anagram(word1,word2):
#     flag=True
#     if len(word1)!=len(word2):
#         flag=False
#     for ch in word1:
#         if ch not in word2:
#             flag=False
#             break
#     return flag
# print(is_anagram("cat","act"))

                                       #OR
def is_anagram(word1,word2):
    srt_w1=sorted(word1)
    srt_w2=sorted(word2)
    return srt_w1==srt_w2
print(is_anagram("cat","act"))
print(is_anagram("silent","listen"))

