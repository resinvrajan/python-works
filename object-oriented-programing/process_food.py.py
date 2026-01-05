
file_path="object-oriented-programing\\Food_Nutrition_Dataset.csv"
fr=open(file_path,"r",encoding="utf-8")
import csv
reader=csv.DictReader(fr)
data=[row for row in reader]
print(data)
count_of_data=len(data)
print(count_of_data)
vitamin=[v.get("vitamin_c") for v in data ]
print(vitamin)
max_val_of_vitamin=max(vitamin)
hieghest_vitamin_food_name=[v.get("food_name") for v in data if v.get("vitamin_c")==max_val_of_vitamin]
print(hieghest_vitamin_food_name)
food_items=[k.get("food_name") for k in data]
print(food_items)


#print highest calorie, and lowest calorie items
item_calorie = {dic.get("food_name"):float(dic.get("calories",0)) for dic in data}
#print(item_calorie)
lstmin=list()
lstmax=list()
max_calorie = max(item_calorie.values())
print("max calorie",max_calorie)
min_calorie = min(item_calorie.values())
print(" min calorie",min_calorie)
for k,v in item_calorie.items():
    if v==min_calorie:
        lstmin.append(k)
    elif v==max_calorie:
        lstmax.append(k)
print(f"min calorie items= {lstmin,min_calorie}, max calorie items ={lstmax,max_calorie}")
#highest protien content food product
food_item_protien = {dic.get("food_name"):float(dic.get("protein",0)) for dic in data}
max_protien = max(food_item_protien.values())
min_protien= min(food_item_protien.values())       
print(min_protien,max_protien)
protmin=[]
protmax=[]
for k,v in food_item_protien.items():
    if v==min_protien:
        protmin.append(k)
    if v==max_protien:
        protmax.append(k)
print(f"max protien items {protmax,max_protien} min protien items {protmin,min_protien}") 
#category wise count
dc_category ={}
for dic in data:
    if dic.get("category") in dc_category:
        
        dc_category[dic.get("category")]+=1
    else:
        dc_category[dic.get("category")]=1
print(dc_category)
print(len(dc_category))