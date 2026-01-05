for r in range(1,6):
    for sp in range(4,r-1,-1):
        print(" ",end="")
    for c in range(1,r+1):
        print("* ",end="")
    print()