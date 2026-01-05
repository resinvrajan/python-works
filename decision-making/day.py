day=int(input("enter a day btwn 1 to 7       "))
if day>=1 and day<=5:
    print("weekday")
elif day>=6 and day<=7:
    print("weekend")
else:
    print("invalid")