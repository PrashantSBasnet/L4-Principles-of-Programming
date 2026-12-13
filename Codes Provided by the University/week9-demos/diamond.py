class A:
    def fun(self):
        print("fun of A called")

class B(A):
    def fun(self):
        print("fun of B called")
    
class C(A):
    def fun(self):
        print("fun of C called")

class D (B, C):
    pass

d = D()
d.fun()
