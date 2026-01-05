"""
*

*args accept any number of parameters as tupple form

"""
def add(*args):
    print(sum(args))
add(10,20)
add(10,20,30)
add(10,20,30,40)
"""
**

** kwargs it accept any number of parameters as dictionary form

"""
def display_person(**kwargs):
    print(kwargs)
display_person(name="resin",age=24,place="chalissery",salery="100000")

"""
both working in one prgrm

"""
def operations(*args,**kwargs):
   op=kwargs.get("key")
   if op=="max":
       return max(args)
   else:
       return min(args)

print(operations(10,20,30,key="max"))
print(operations(10,20,30,key="min"))


"""
"""
# class Numbercount:
#     def solution(*args,**kwargs):
#         k=kwargs.get("key")
#         c=0
#         for i in args:
#             if i==k:
#                 c+=1
#         return c        



# number_instance = Numbercount()
# print(number_instance.solution(10,20,10,2,0,10,10,1,0,10,20,3,0,50,key=10))

class NumberCount:
    def solutions(self,*args,**kwargs):
        k=kwargs.get("key")
        count=0
        for i in args:
            if i==k:
                count+=1
        return count
number_instance=NumberCount()
print(number_instance.solutions(10,20,10,2,0,10,10,1,0,10,20,3,0,50,key=10))
