d1 = {
    1 : "c", #entry
    2: "C++",
    "python":3,
    345.436:True,
    25436576:"java",
    5 : "java"
}
print(d1)
print(d1[2])
d1['kotlin'] = 'android'
print(d1)

d2 ={
    6:"swift",
    7:"php"
}

d1.update(d2)
print(d1)
print(d1.keys())
print(d1.values())

for i in d1:
    print(d1[i])

for i in d1.values():
    print(i)

for k,v in d1.items():
    print(k,' : ',v)