class ClosesetNumberToZero:
    def solution(self,arr):
        clossest_number=arr[0]
        for num in arr:
            if abs(num)<abs(clossest_number):
                clossest_number=num
            if clossest_number<0 and abs(clossest_number) in arr:
                return abs(clossest_number)
            else:
                return clossest_number
clst_instance=ClosesetNumberToZero()
print(clst_instance.solution([-2,-3,2,3,4]))

