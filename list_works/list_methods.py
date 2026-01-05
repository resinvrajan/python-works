languages=["c","c++","java"]
# languages.append("python")
# print(languages)
# languages.insert(2,"javascript")
# print(languages)


# languages.remove("java")
# print(languages)

# rmoved=languages.pop(1)
# print(rmoved)
# print(languages)
print(languages.index("java"))
print(languages.count("java"))
languages.sort()
print(languages)
languages.sort(reverse=True)
print(languages)
languages.reverse()
print(languages)

harshi=["mohanlal","jaya surya","jayaram"]
adhi=harshi.copy()
adhi[1]="lal"
print(harshi)
print(adhi)