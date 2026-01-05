access
class Parent:
    def __init__(self):
        self.public_var = "i am public"
        self._protected_var = "i am protected"
        self.__private_var = "i am private"
    
    def access_from_same_class(self):
        print("inside parent class:")
        print("public:", self.public_var)
        print("protected:", self._protected_var)
        print("private:", self.__private_var)

class Child(Parent):
    def access_from_subclass(self):
        print("inside child class (subclass):")
        print("public:", self.public_var)
        print("protected:", self._protected_var)
        try:
            print("private:", self.__private_var)

class Stranger:
    def access_from_other_class(self, obj):
        print("inside stranger class (unrelated):")
        print("public:", obj.public_var)
        print("protected:", obj._protected_var) #not recommended
        try:
            print("private:", obj.__private_var)
        except AttributeError:
            print("private: cannot access (attributeerror)")
#demo
p = Parent()
c = Child()
s = Stranger() 

print("\n access from same class:")
p.access_from_subclass()

print("\n access from SUBCLASS:")
c.access_from_subclass()

print("\n access from other class:")
s.access_from_other_class(p)           
    