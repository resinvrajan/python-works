arr=[10,20,30,40,50]
square_dict={num:num*2 for num in arr}
print(square_dict)

arr1=[4,5,6,7]
total=sum(arr1)
result=[total-num for num in arr1]
print(result)

words=["am","in","on","off","in","out","off"]
# wc={}
# for w in words:
#     if w in wc:
#         wc[w]+=1
#     else:
#         wc[w]=1
        
wc={w:words.count(w) for w in words}
print(wc)