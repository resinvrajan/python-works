file_path="python-works\\file_operations.py\\titanic\\dataset.csv"
fr=open(file_path,"r")
import csv
reader=csv.DictReader(fr)
data=[row for row in reader]
# print(data)
# for i in data:
#     print(i.get("Name"))
all_p_names=[dic.get("Name") for dic in data]
# print(all_p_names)
male_count=len([p for p in data if p.get("Sex")=="male"])
# print(male_count)
female_count=len([p for p in data if p.get("Sex")=="female"])
# print(female_count)
survived=len([s for s in data if s.get("Survived")=="1"])
# print(survived)
passengers_count=len(data)
# print("passenger count",passengers_count)
survived_unsrived=[p.get("Survived") for p in data]
# print("survived=",survived_unsrived.count("1"),"unsurvived=",survived_unsrived.count("0"))
male_female_count=[p.get("Sex") for p in data]
# print("male count=",male_female_count.count("male"),"female count =",male_female_count.count("female"))
all_class=[p.get("Pclass") for p in data]
class_count={c:all_class.count(c) for c in all_class}
# print(class_count)
all_age=[int(a.get("Age")) for a in data if a.get("Age").isdigit()]
oldest_age=max(all_age)
yungest_age=min(all_age)
print("oldest=",oldest_age,"yungest=",yungest_age)
yungest=[(a.get("Name"),a.get("Age")) for a in data if a.get("Age").isdigit() and int(a.get("Age"))==yungest_age]
print(yungest)
oldest=[(a.get("Name"),a.get("Age")) for a in data if a.get("Age").isdigit() and int(a.get("Age"))==oldest_age]
print(oldest)
boarding_stations=[p.get("Embarked") for p in data if len(p.get("Embarked"))>0]
bc={s:boarding_stations.count(s) for s in boarding_stations}
print(bc)
childrens_below_10=[p for p in data if p.get("Age").isdigit() and int(p.get("Age"))<10]
print(len(childrens_below_10))
survived_children=[ p for p in childrens_below_10 if p.get("Survived")=="1"]
print("survived children",len(survived_children))

survived_rate=(survived/len(data))*100
print(survived_rate)

total_males=[p for p in data if p.get("Sex")=="male"]
total_females=[p for p in data if p.get("Sex")=="female"]
male_survived=[p for p in total_males if p.get("Survived")=="1"]
female_survived=[p for p in total_females if p.get("Survived")=="1"]
male_survived_rate=(len(male_survived)/len(total_males))*100
female_survived_rate=(len(female_survived)/len(total_females))*100
print("female survived rate=",female_survived_rate,"male survived rate=",male_survived_rate)

all_clas=[p.get("Pclass") for p in data]
cl_count={c:all_clas.count(c) for c in all_clas}
print(cl_count)
all_survived_clas=[p.get("Pclass") for p in data if p.get("Survived")=="1"]
cl_sur={s:all_survived_clas.count(s) for s in all_survived_clas}
print(cl_sur)

for k,v in cl_count.items():
    s_p=cl_sur.get(k)
    rate=(s_p/v)*100
    print(k,"=",rate)
    