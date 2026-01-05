# deepcopy used in nested lists
# its work in outer object and inner object
from copy import deepcopy
arun_ft_food=[
    ["dosa","tea"],
    ["meals","tea"],
    ["chapathi","tea"]
]
resin_ft_food=deepcopy(arun_ft_food)
resin_ft_food[0][0]="idly"
print(resin_ft_food)
print(arun_ft_food)