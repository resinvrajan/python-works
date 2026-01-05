# rcursive aproch without base condition

# def say_hi(limit):
#     print("hi")
#     return say_hi(limit)
# say_hi(3)

# recursive aproach with base condition
def display_hello_world(limit):
    if limit==0:
        return
    print("hello world")
    return display_hello_world(limit-1)
display_hello_world(5)

def display_numbers(limit):
    if limit==1:
        return 1
    print(limit)
    return display_numbers(limit-1)
print(display_numbers(10))
print(display_numbers(15))

