file_path="errorhandling\\numbers.txt"
try:
    fr=open(file_path,"r")
    numbers=[]
    for line in fr:
        try:
            num=int(line)
            numbers.append(num)
        except Exception as e:
            continue
    print(numbers)
    print("max =",max(numbers))
    print("min =",min(numbers))
    print("sum =",sum(numbers))
    count_num={n:numbers.count(n) for n in numbers}
    print(count_num)
    max_val=max(count_num.values())
    most_frequent_num=[k for k,v in count_num.items() if max_val==v ]
    print(most_frequent_num)


except Exception as e:
    print(e)