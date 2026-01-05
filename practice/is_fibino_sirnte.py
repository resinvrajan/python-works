class IsFibinociNumber:
    def solution(self,number):
        is_fibino_number=False
        p=0
        c=1
        n=p+c
        while n<=number :
            n=p+c
            p=c
            c=n
            if n==number:
                is_fibino_number=True
                
        return is_fibino_number
instance=IsFibinociNumber()
print(instance.solution(5))