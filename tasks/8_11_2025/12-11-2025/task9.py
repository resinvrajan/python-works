data = [{1, 2, 3}, {2, 3, 4}, {3, 4, 5}]
common=data[0]
for n in data:
    common=common.intersection(n)
print(common)
    
