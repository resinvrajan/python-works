A = {1, 2, 3, 4, 5}
B = {4, 5, 6, 7, 8}
common=A.union(B)
difference=A.difference(B)
sym_diff=A.symmetric_difference(B)
print("common elemnts is ",common)
print("Elements present in A but not in B ",difference)
print("The symmetric difference between A and B ",sym_diff)
