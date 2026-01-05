print("choose options \n1. Chocolate\n2. Vanilla\n3. Strawberry\n4. Butterscotch")
option_num=int(input("enter the option number "))
match option_num:
    case 1:
        print("You chose Chocolate flavor.")
    case 2:
        print("You chose Vanila flavor.")
    case 3:
        print("You chose Strawberry flavor.")
    case 4:
        print("You chose Butterscotch flavor.")
    case _:
        print("invalid")