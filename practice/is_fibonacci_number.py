class IsFibonociNumber:
    def solutions(self,number):
        is_fibo_number=True
        lis=[]
        a=0
        b=1
        count=0
        while count<(number+number):
            lis.append(a)
            temp=a+b
            a=b
            b=temp
            count+=1
        if number in lis:
            is_fibo_number=True
        else:
            is_fibo_number=False


        print (is_fibo_number)
   
    
instance=IsFibonociNumber()
instance.solutions(5)
