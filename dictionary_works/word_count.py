# words=["hai","hello","hai","hello","python"]
# empty={}
# for w in words:
#     if w not in empty:
#         empty[w]=words.count(w)
# print(empty)
   

   #or

# words=["hai","hello","hai","hello","python"]
# empty={}
# for w in words:
#     if w not in empty:
#         count=1
#         empty[w]=count
#     else:
#         empty[w]=count+1
# print(empty)

            #or
words=["hai","hello","hai","hello","python"]
empty={}
for w in words:
    if w in empty:
        empty[w]+=1
    else:
        empty[w]=1
print(empty)