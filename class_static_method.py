#class static method
class MyClass:
    def instance_method(self):
        print("called instance method")
        
    @classmethod
    def class_method(cls):
        print("called class method")

    @staticmethod
    def static_method():
        print("called static method")

obj = MyClass()
obj.instance_method()
MyClass.class_method()
Myclass.static_method()

eg1.class level data
class Employee:
    company_name = "openai" # class-level data

    @classmethod
    def change_company(cls, new_name):
        cls.company_name = new_name
Employee.change_company("google")
print(Employee.company_name)  #utput : google 

eg2. static method (utility helper)
class Math:
    @staticmethod
    def add(x, y):
        return x + y
print(Math.add(10,5)) # 15        