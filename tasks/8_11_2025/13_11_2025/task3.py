fruits = ["apple", "banana", "cherry", "apple"]
updated_list=[]
for w in fruits:
    if w not in updated_list:
        updated_list.append(w)
print(updated_list)