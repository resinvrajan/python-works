weight_in_kg=int(input("enter weight in kg "))
hieght_in_cm=int(input("enter your hight in cm "))
height_in_meter=hieght_in_cm/100
bmi=weight_in_kg/(height_in_meter**2)
print(bmi)