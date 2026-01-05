word1="silent"
word2="sent"
is_container_word=True
for c in word2:
    if c not in word1:
        is_container_word=False
        break
print(is_container_word)
#or
print("or\n\n")
if set(word2).issubset(set(word2)):
    print("container")
else:
    print("not container")




