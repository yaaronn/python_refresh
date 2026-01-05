inheritance
code reusability
class dad:
    def house(self):
        print("i am from dad class")
        
class son(dad):
    def factory(self):
        print("i am from factory class")

s= son()
s.house()
s.factory()
---
eg. app
class app1:
     def v1(self):
         print("orders")

class app1_1(app1):
     def v2(self):
        print("refund")

a=app1_1()
a.v1()
a.v2()
---
page1
class dad:
    def house(self):
        print("red")
class son(dad):
    def factory(self):
        print("yellow")
s=son()
s.factory()
s.house()
 page 2
from course.class_object.inherit_ex import dad

class son(dad):
    def factory(self):
        print("white")
    def house(self):
        print("yellow")
s=son()
s.factory()
s.house()
        