# map function


lst=[1,2,3,4,5,6,7,8]
square=list(map(lambda n:n**2,lst))
cube=list(map(lambda n:n**3,lst))
add_five=list(map(lambda n:n+5,lst))
print(square)
print(cube)
print(add_five)