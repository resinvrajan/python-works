name="RESIN V RAJAN"
print(name.casefold())
print(name.capitalize())
print(name.isdigit())
num="123456789"
print(num.isdigit())

text="programingspro"
pos=text.index("pro")
frequency=text.count("r")
print(pos)
print(frequency)
print(text.isalpha())
qwe="re123"
print(qwe.isalnum())
print(text.find("e"))
print(text.find("pro"))
print(text.rfind("pro"))


text1=",programin,pro,"
new_text=print(text1.strip(","))
print(new_text)
new_text1=print(text1.rstrip(","))
new_text1=print(text1.lstrip(","))

text2="programing,is,simple"
words=text2.split(",")
print(words)