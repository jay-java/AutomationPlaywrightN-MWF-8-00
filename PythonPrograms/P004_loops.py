#repeatative task
#for
for i in range(1,11):
    print(i)
for j in range(12):
    print(j)

for i in range(10,0,-1):
    print(i)
#while
#( < , +) (>,-)
a = 1
while(a <= 10):
    print(a)
    a =  a+1

b=10
while(b >= 1):
    print(b)
    b= b-1


for i in range(1,4):#row
    for j in range(1,4): #column
        print("*",end="")
    print()

for i in range(1,6):#row
    for j in range(1,i+1):
        print("*",end="")
    print()

for i in range(1,6):#row
    for j in range(1,i+1):
        print(j,end="")
    print()

for i in range(1,6):#row
    for j in range(1,i+1):
        print(i,end="")
    print()

for i in range(1,6):#row
    for s in range(4,i-1,-1):
        print(" ",end="")
    for j in range(1,i+1):
        print("*",end="")
    print()

for i in range(1,6):#row
    for s in range(4, i - 1, -1):
        print(" ", end="")
    for j in range(1,i+1):
        print("* ",end="")
    print()

for i in range(1,6):#row
    for s in range(2, i+1):
        print(" ", end="")
    for j in range(5,i-1,-1):
        print("* ",end="")
    print()

for i in range(1,6):#row
    for s in range(2, i+1):
        print(" ", end="")
    for j in range(5,i-1,-1):
        print("*",end="")
    print()

counter=1
for i in range(1,6):#row
    for j in range(1,i+1):
        print(counter,end=" ")
        counter = counter+1
    print()

