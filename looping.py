looping
for loop, while loop

for loop
names= ['qwe','ert','asd','dfg','hjk']
for lest in names:
    print(lest.upper())
    
while loop
correct_pin='1234'
entered_pin=''

while entered_pin!=correct_pin:
    entered_pin=input("enter your correct pin:")

print('access granted')    
--
names=[1,2,3,4,6,7,8,5,9,10]
for i in names:
    if i==5:
        break
    print(i)    
---
write only the positive numbers?
n=[10,-5,4,-7,1]
for i in n:
    if i<0:
        continue
    print(i)  
---
n=[1,2,3]
for i in n:
    pass #future logic implication.
---
countdown
count=5
while count>0:
    print(f"countdown: {count}")
    count-=1    
print("time's up")    
---
items=[]
while True:
    item=input("add item(type 'done' to finish):")
    if item.lower()=="done":
        break
    items.append(item)
print("Items in cart:", items)
