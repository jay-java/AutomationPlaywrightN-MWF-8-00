# access property of one class to another class -> inheritance
# to make our code reusable
#single
class A: #parent
    def __init__(self):
        print("constructor of A")
    def classA(self):
        print("class A")

class B(A): #child
    def __init__(self):
        print("constructor of B")
    def classB(self):
        print("class B")

b = B()
b.classA()
b.classB()

#multilevel
class C(B):
    def classC(self):
        print("class C")

c = C()
c.classA()
c.classB()
c.classC()

#multiple
class Parent1:
    def classParent1(self):
        print("class Parent1")

class Parent2:
    def classParent2(self):
        print("class Parent2")

class Child(Parent1,Parent2):
    def classChild(self):
        print("class Child")

child = Child()
child.classParent1()
child.classParent2()
child.classChild()

#hierarchical
class Child2(Parent1):
    def classChild2(self):
        print("class Child2")

child2 = Child2()
child2.classParent1()
child2.classChild2()