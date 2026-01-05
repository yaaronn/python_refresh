class Student:
    def say_hello(self):
        print("hi, im a student!")
s1 = Student() #
s1.say_hello() #s1.say_hello(s1)
---
constructor
class Student:
    def __init__(self,fname,age):
        self.x = fname
        self.y = age

    def display(self):
        print(f"Name: {self.x}, Age: {self.y}")
s1=Student("gowtham",33)
s1.display()
Name: gowtham, Age: 33
** Process exited - Return Code: 0 **
---
class Employee:
    def __init__(self,name,aadhar):
        self.name = name         #stored once
        self.aadhar = aadhar     #stored once
    def enter_office(self):
        print(f"{self.name} enters using aadhar {self.aadhar}.")
    def open_bank_account(self):
        print(f"bank account opened for {self.name} with aadhar {self.aadhar}.")
emp1 = Employee("yesh","1234-5678-4321")
emp1.enter_office()
emp1.open_bank_account()
---
class Mathtools:
    def square(self,n):
        return n * n
    def cube(self,n):
        return n * n * n
tool = Mathtools()
print(tool.square(4))        
        
        