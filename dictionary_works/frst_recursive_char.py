word="balloon"
wc={}
for ch in word:
    if ch in wc:
        print(ch,"is first recursive character")
        break
    else:
        wc[ch]=1

    
def first_recursive_function(words):
    wc={}
    for ch in words:
        if ch in wc:
            return ch
        else:
            wc[ch]=1
    return None
print(first_recursive_function("hello"))
print(first_recursive_function("python"))
