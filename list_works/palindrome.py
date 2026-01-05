def palindrome_works(words):
    p_words=[]
    for w in words:
        if w==w[::-1]:
            p_words.append(w)
    return p_words
print(palindrome_works(["cat","act","dam","mad","malayalam","madam"]))

