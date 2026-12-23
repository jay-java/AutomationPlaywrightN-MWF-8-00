#String is sequence of characters - terminated with null character
s = "Here Is My String"
print(s)
print(len(s))
print(type(s))
print(s.count("s"))
print(s.lower())
print(s.upper())
print(s.index("H"))
print(s.isnumeric())
print(s.isalnum())
print(s.isalpha())
print(s.find("e"))
print(s.startswith("Here"))
print(s.endswith("ng"))
s1 = "tops"
print(s1.strip())
print(s1.lstrip())
print(s1.rstrip())
print(s1.capitalize())
print(s1.center(20,"-"))

#string slicing

#      01234567890123456
str = "tops technologies"
#      76543210987654321

print(str[0:4])
print(str[5:9])
print(str[4:])
print(str[:15])
print(str[1:13:2])
print(str[-1])
print(str[-12:-1])
print(str[-12:])
print(str[:-5])
print(str[-15:-4:2])