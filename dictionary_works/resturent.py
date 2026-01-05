menu_items={"biriyani":160,"pathiri":10,
            "chaya":10,"snaks":20,
            "veg bitiyani":150,"meals":100}

for v in menu_items.keys():
    print(v)
print("################3") #njan chuma akitha manasilavan oro section
for k,v in menu_items.items():
    print(k,v)
print("################3")
value=50
for k,v in menu_items.items():
    if v<50:
        print(k,v)
print("################3")
item_price=menu_items.get("biriyani",0)
print(item_price)
print("################3")
if "mandhi"  in menu_items:
    menu_items["mandhi"]+=20
else:
    menu_items["mandhi"]=200
print(menu_items)