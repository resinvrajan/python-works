words=["profession","cat",'act',"program","dam","process","process"]
pro_words={w for w in words if w.startswith("pro")}
print(pro_words)
am_words={w for w in words if w.endswith("am")}
print(am_words)