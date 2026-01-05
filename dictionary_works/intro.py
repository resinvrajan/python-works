superhero={"name":"minalmurali","universe":"basil universe","powers":"run,magnet"}
print(superhero["name"])
print(superhero["powers"])



employee={"id":1234,"name":"resin","department":"datascience","location":"chalissery","salery":0}
print(employee["name"])
employee["email"]="resinvraajan@gmai.com"
print(employee)
employee["salery"]=1200
print(employee)
if "id" in employee:
    print("exist")
else:
    print("not exist")