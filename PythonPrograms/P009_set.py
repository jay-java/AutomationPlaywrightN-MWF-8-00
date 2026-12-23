# list=[1,2,3,"python",23.345,True]
set = {1,2,3,"python",456.456,True,False,345775656765}
print(set)
set.add(12)
print(set)

s1 = {1,2,3}
s2 = {3,4,5}
# s1.update(s2)
# print(s1)
s3 = s1.intersection(s2)
print(s3)

s4 =  s1.union(s2)
print(s4)

s5 = s1.difference(s2)
print(s5)

for i in set:
    print(i)
