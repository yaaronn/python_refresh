exception_handling
zerodivisionerror dividing a number by 0. 10/0
valueerror   ivalid value for a function(eg int("abc"))
typeerror wrong data type used in operation.(eg "abc+10")
indexerror accessing out of range list index (eg my_list[10])
keyerror accessing a non-existing key in a dictionary (my_dict["not_found"])
attributeerror accessing a non-existing attribute of an object (none.upper())
filenotfounderror file not found when opening open("abc.txt")
importerror trying to import a missing module (import naot a module)
nameerror using a variable that was never defined print(xyz)
indentationerror incorrect indentation code not properly indented
syntaxerror writing invalid python code if true print("hi")
runtimeerror generic error not falling into other categories rare cases
stopiteration raised by next() when iterator is exhausted in loops and generators
memoryerror program runs out of memory working with huge data
recursionerror too many recursive calls a function calls itself endlessly.
eg1.
try:
    number_of_items = int(input("how many items? "))
    total_price = 200 * number_of_items
    average_price = total_price / number_of_items
    print("average price:", average_price)
except ZeroDivisionError:
    print(" you cannot order 0 items.")

print("next code block") 
eg 2.
try:
    number_of_items = int(input("how many items? "))
    total_price = 200 * number_of_items
    average_price = total_price / number_of_items
    print("average price:", average_price)
except exception:
    print(" you cannot order 0 items.")
except FileNotFoundError:
    print("file not found")
finally:
    print("logout")    

print("next code block")
---
why u cant handle exception in if else?
#if-else only checks known problems
number_of_items =  0
if number_of_items = 0:
    print("cannot divide by zero")
else:
    print(200 / number_of_items)
if the user instaed of using number if he enters abc then it cant be handled
program gets blocked or stopped.
    