civil_score=int(input("enter the civilscore"))
if civil_score in range(300,550):
    print("poor")
elif civil_score in range(550,650):
    print("average")
elif civil_score in range(650,750):
    print("good")
elif civil_score in range(750,901):
    print("excelent")
else:
    print("invalid")