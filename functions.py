functions
it is a block of reusable code
return returns the data to some other variables or object.

def great(name):
    print(f"hello {name}, welcome")

great("yesh")  
---
def add(a,b):
     return(a+b)
result=add(1,3)
print(result)     
---
def create_profile(**kwargs):
    print("user profile")
    for key,value in kwargs.items():
        print(f"{key} :{value}")

create_profile(name="yesh", age=32, job="data engineer")        