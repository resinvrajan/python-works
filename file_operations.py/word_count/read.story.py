story_path="python-works\\file_operations.py\\word_count\\story.txt"
fr_story=open(story_path,"r")
wc={}
for line in fr_story:
    line=line.rstrip("\n")
    words=line.split(" ")
    for w in words:
        w=w.rstrip(",")
        w=w.rstrip(".")
        if w in wc:
            wc[w]+=1
        else:
            wc[w]=1
print(wc)
max_value=max(wc.values())
print(max_value)
max_word=[k for k,v in wc.items() if v==max_value and k.isalpha()]
print(max_word)