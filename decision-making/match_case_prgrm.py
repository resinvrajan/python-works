day=int(input("enter day   "))
match day:
    case 1:
        print("monday")
    case 2:
        print("tue")
    case 3:
        print("wed")
    case 4:
        print("thu")
    case 5:
        print("fri")
    case 6:
        print("sat")
    case 7:
        print("sun")
    case _:
        print("invalid")