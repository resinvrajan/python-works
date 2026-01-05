# shallowcopy is use to copy outer  object 

from copy import copy
arun_clr=["red","blue","yellow"]
resin_clr=copy(arun_clr)
resin_clr.append("black")
print(arun_clr)
print(resin_clr)

