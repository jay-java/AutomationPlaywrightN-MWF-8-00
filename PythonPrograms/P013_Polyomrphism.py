# poly -> many , morphism -> forms
# compile time ->overloading(not supported)
# runtime -> overriding(same function name, same parameter, diff class, inheritance)
class classA:
    # def add(self,a,b):
    #     return a+b

    def add(self, a, b, c):
        print("parent add called")
        return a + b + c

    def sub(self, a, b):
        print("parent sub called")
        return a - b

class classB(classA):
    def add(self, a, b, c):
        print("child add called")
        super().add(12,23,34)
        return a + b + c

    def sub(self, a, b):
        print("child sub called")
        super().sub(32,21)
        return a - b


obj = classA()
a = obj.add(12, 12, 435)
print("a = ", a)

b = classB()
res = b.add(1, 2, 3)
print("res = ", res)
r1 =  b.sub(3,2)
print("r1 = ", r1)