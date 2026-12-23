# list is datatype in python where we can store and manipulate any type of data
from enum import FlagBoundary
# list is mutable(you can change values in list)
# list is ordered collection
list = [1,2,3,4,5]
list1 = ["java","python","dart","kotlin"]
list2 = [34.3,35.56,676.67,786.,56]
list3 = [True,False,1,2,456.546,"name",12,3,4,5,1,32,2]
print(type(list3))
print(list3[1])
print(list3.index(2,4))
print(list3.count(1))
new_list = list3.copy()
print(new_list)
list3.append("python")
print(list3)
l1 = [1,2,3]
list3.extend(l1)
print(list3)
list3.pop()
print(list3)
list3.insert(2,"java")
print(list3)

for i in list3:
    print(i)

