class ClassName:
    # constructor-> is special memer function of class,
    # which automatically called when you create object
    #overloading of cons in python is not supported
    def __init__(self):
        print("this is constructor")

    def __init__(self, a, b):
        print("this is constructor")

    def __init__(self,name):
        print("this is constructor")

    def myFun(self):
        print('my function in class')

#
# objName = ClassName(12,23)
# objName.myFun()
#
# obj1 = ClassName(1,2)

obj = ClassName("python")

class User:
    cname = "XYZ"
    def __init__(self,name,contact,address):
        self.name = name
        self.contact = contact
        self.address = address
        print(name,contact,address)

    def myFun(self):
        print('my function in user')

    def showData(self):
        print(self.name,self.contact,self.address,self.cname)
u1 = User("python",9876546,"ahmedabad")
u1.myFun()
u1.showData()
