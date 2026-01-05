words=["cat","act", "madam", "hello","madam"]
palindrome=[]
for w in words:
    
    if w==w[::-1] and w not in palindrome:
        palindrome.append(w)
print(palindrome)