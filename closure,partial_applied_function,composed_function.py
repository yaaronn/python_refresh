closure
def outer(msg):
    def inner():
        return f"message is: {msg}"
    return inner

say_hi = outer("vanakkam da mapla")
print(say_hi())
---
partially applied function
normal function
eg.
def calculate_price(base_price, tax_rate):
    return base_price * (1+tax_rate)

print(calculate_price(1000,0.18)) # 1180.0
print(calculate_price(500,0.18)) # 590

eg2.
from functools import partial

# step1: define the original function
def calulate_price(base_price, tax_rate):
    return base_price * (! + tax_rate)

#step2: create a partially applied function with GST fixed
price_with_gst = partial(calculate_price, tax_rate=0.18)

#step3: create a partially applied functionwith gst fixed
print(price_with_gst(1000))    #1180.0
print(price_with_gst(500))  #590.0
----
eg3.
from functools import partial

def create_email(username, domain):
    return f"{username}@{domain}"

gmail = partial(create_email, domain="gmail.com")
ymail = partial(create_email, domain="ymail.com")

print(gmail("gowtham"))  #gowtham@gmail.com 
print(ymail("rahul"))  #rahul@ymail.com
------
composed function
a composed function is when the output of one function becomes the input of another like f(g(x)).
eg.
def add(x):
    return x+2
def multi(x):
    return x*2
def composed(x):
    return add(multi(x)) 
print(composed(2)) #6
----
a callback function is a function that you pass an argument to another function
so that it can be called(executed) later, usually after some action is completed.
eg.
def on_button_click(callback)
    print("button clicked")

def show_message():
    print("hello gowtham, welcome!")
on_button_click(show_message)
----
recursive function
it is a function that calls itself in order to solve a saller version of the small problem.
eg.
def factorial(n):
    if n = 1: 
        return 1
    return n*factorial(n-1)
print(factorial(5))
eg2.
def countdown(n):
    if n = 0:
        print("Boom!")
        return
    print(n)
    countdown(n - 1)
print(countdown(5))
----
generator function
a generator function is a special type of function that uses the yield keyword
to return values one by one, instead of returning everything at once.
    