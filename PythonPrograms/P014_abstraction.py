# hiding internal details and showing essential information to user
# ABC - abstract base class
from abc import ABC, abstractmethod
class RBI(ABC):
    @abstractmethod #decorator
    def HL(self):
        pass
    @abstractmethod
    def PL(self):
        pass
class HDFC(RBI):
    def insurance(self):
        print("HDFC insurance")
    def HL(self):
        print("HDFC HL")
    def PL(self):
        print("HDFC PL")
class PythonBank(RBI):
    def xyz(self):
        print("XYZ feature in python")

    def HL(self):
        print("python HL")
    def PL(self):
        print("python PL")

h = HDFC()
h.insurance()
h.HL()
h.PL()
p = PythonBank()
p.xyz()
p.HL()
p.PL()