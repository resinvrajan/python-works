def is_anagram(word1,word2):
    is_anagram_word=True
    if (len(word1)!=len(word2)):
        is_anagram_word=False
    for ch in word1:
        ch_count_of_w1=word1.count(ch)
        ch_count_of_w2=word2.count(ch)
        if ch_count_of_w1!=ch_count_of_w2:
            is_anagram_word=False
    return is_anagram_word
print(is_anagram("cat","act"))
