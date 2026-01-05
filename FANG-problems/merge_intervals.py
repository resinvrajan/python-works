class MergeIntervels:
    def solution(self,intervels):
        
        merged=[]
        merged.append(intervels[0])
        for lst in intervels:
            if merged[-1][1]>=lst[0]:
                merged[-1][1]=lst[1]
            else:
                merged.append(lst)
        return merged
merged_instance=MergeIntervels()
print(merged_instance.solution([[1,3],[2,6],[8,10],[15,18]]))

# class Words:
#     def longest_comon_prefix(self,words):
#         lst=[]
#         for w in words:
#             for c in w:
#                 for i in range(len(words)):
#                     if w[i] in w[i+1]:





    



        
            

        