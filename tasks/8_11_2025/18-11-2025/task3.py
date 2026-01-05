years=[2005,2004,2008,2010,2024,2028,2024,2005]
leap_year=[]
for y in years:
    if (y%100==0 and y%400==0) or (y%100!=0 and y%4==0):
        leap_year.append(y)
print(leap_year)
re_leap=[]
new=[]
for i in leap_year:
    if i in re_leap:
        new.append(i)
    else:
        re_leap.append(i)
print(new)
