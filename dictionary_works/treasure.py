treasure={"box1":"gold","box2":"silver","box3":"diamond","box4":"platinum"}
print(treasure["box3"])
treasure["box5"]="iron"
print(treasure)
if "box6" not in treasure:
    treasure["box6"]="copper"
print(treasure)
for k in treasure:
    print(k,treasure[k])
for k in treasure:
    print(k)

# allkeys=treasure.keys()
# print("#####################")
# print(allkeys)
# for k in allkeys:
#     print(k)

            #or
for k in treasure.keys():    #return key 
    print(k)

for v in treasure.values():   #return  values
    print(v)

for k,v in treasure.items(): # returm key and value
    print(k,v)

print(treasure.get("box10"))
print(treasure.get("box1"))
print(treasure.get("box10","empty box"))


value=treasure.pop("box4")
print(treasure)
print(value)

