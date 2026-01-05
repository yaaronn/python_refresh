condition formatting
age=15
if age>= 18:
    print("you are eligible to vote")
else:
    print("you are not eligible to vote")

marks=75
if marks>=75:
    print("you got grade A")
elif marks>=70:
    print("you got grade B")
elif marks>=50:
    print("you got grade C")
else:
    print("you got Fail")

age=18
has_license="yes"
if age>=18:
    if has_license == "yes":
        print("you can drive")
    else:
        print("go and take license") 
else:
    print("you are too young to drive")    
---
multiple statements
order_amount=1000
days="sat"
memebership="no"
if (order_amount>=1000 and days in ['sat','sun']) or memership=='gold'
    print('20% discount')
else:
     print('no discount')    