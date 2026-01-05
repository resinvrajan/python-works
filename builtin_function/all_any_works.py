# all function

lst=[10,20,11,30,40,50]
even_t_f=list(map(lambda n:n%2==0,lst))
is_all_even=all(even_t_f)
print(is_all_even)

# any function

lst=[10,20,11,30,40,50]
even_t_f=list(map(lambda n:n%2==0,lst))
is_all_even=any(even_t_f)
print(is_all_even)


lst1=["housefull","beautiful","peaceful","harmful","thinkful","pwerful"]
ful_t_f=[w.endswith("ful") for w in lst1]
is_all_ful=all(ful_t_f)
print(is_all_ful)

words=["program","problem","perfect","apple"]
pro_strt_t_f=[w.startswith("pro") for w in words]
is_any_pro=any(pro_strt_t_f)
print(is_any_pro)

# checking number is prime

number=15
print(not any(number%i==0 for i in range(2,number) ))