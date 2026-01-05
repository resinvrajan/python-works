class Fibonoci:
    def solutions(slef,number):
        a=0
        b=1
        count=0
        while count<number:
            print(a,end=" ")
            temp=a+b
            a=b
            b=temp
            count+=1
instance=Fibonoci()
instance.solutions(10)