numbers={100,200,300,400,300}
print(numbers)
print("##########################################")
set_a={100,200,300,400}
set_b={10,20,30,300,400,40}
union_set=set_a.union(set_b)
intersection_set=set_a.union(set_b)
difference=set_a.difference(set_b)
print(union_set)
print(intersection_set)
print(difference)
print(set_a.issuperset(set_b))

set_c={100,200,300}
set_d={100}
print(set_c.issuperset(set_d))
print(set_d.issuperset(set_c))

food_items={"tea","dosa","coffee"}
food_items.add("fried rice")
print(food_items)
food_items.remove("tea")
print(food_items)