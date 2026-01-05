words = ["hello","hai","hello","is"]
recursive=[]
not_recursive=[]
for w in words:
    if words.count(w)>1 and w not in recursive:
        recursive.append(w)
    elif words.count(w)==1:
        not_recursive.append(w)
print(recursive,"recursive")
print(not_recursive,"not recursive")
        
