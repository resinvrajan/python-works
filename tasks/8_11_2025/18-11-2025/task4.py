numbers=[150,151,153,148,153,16341,1700,16341,153]
arm_nums=[]
for num in numbers:
    sum=0
    temp=num
    lenght=len(str(num))
    while temp>0:
        digit=temp%10
        sum+=digit**lenght
        temp=temp//10
    if sum==num:
        arm_nums.append(num)
print(set(arm_nums))



   
