#functions is block of code to execute specific task
print("msg")

#2 types
#1.pre-define
a = int(input("enter value : "))
print(a)
#2.user define
# def functionName(parameter,parameter):
#     return value

#1.without return type without parameter
def myFun(): #function definition
    print("this is my function")
#2.without return type with parameter
def add(a,b):
    print("addition of a and b = ",(a+b))

def userName(fname,lname="lastname"):
    print("first name = ",fname)
    print("last name = ",lname)

#3.with return type without parameter
def call():
    print("call function with return type without parameter")
    return 123

#4.with return type with parameter
def fun(name):
    print("name = ",name)
    return name

def getNum(num):
    print("num is coming when fun called = ",num)
    return num*num

#in this functino parameters will consider as tuple
def myFunName(*args):
    for a in args:
        print(a)
    print(type(args))

#in this functino parameters will consider as dictionary
def funKwargs(**kwargs):
    print(kwargs)
    for k,v in kwargs.items():
        print(k,v)

myFun() #function calling
add(10,20)
userName("user's firstname","user's lastname")
userName(lname="lastname",fname="firstname")
userName("firstname")
ret = call()
print(ret)
r =fun("user name")
print(r)

num = int(input("enter a number"))
res = getNum(num)
print("square of num = ",res)

myFunName(1,2,3,"python",2345.456)
funKwargs(a = 1,name="python",contact = 968746541)
