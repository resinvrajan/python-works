file_path="errorhandling\\abcd.txt"
try:
    fr=open(file_path,"r")

    for line in fr:
        print(line)

