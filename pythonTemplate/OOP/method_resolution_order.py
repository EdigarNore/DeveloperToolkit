
class A:

    def show(self):
        print("Method from class A")


class B(A):

    def show(self):
        print("Method from class B")


class C(A):

    def show(self):
        print("Method from class C")


class D(B, C):
    pass


object1 = D()

object1.show()

print("\nMethod Resolution Order:")

for cls in D.mro():
    print(cls.__name__)
