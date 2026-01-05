lambda
add= lambda (a,b) : a+b
print(add(1,3))
square = lambda x : x*x
print(square(2))
map eg.
fruits =['apple','banana','mango']
result = list(map(lambda fruit : fruit : fruit.upper(),fruits))
print(result)
filter eg.
num=[1,2,3,4,5,6]
even = list(filter(lambda x : x % 2 ==0, nums))
print(even)
reduce eg.
from functools import reduce
nums = [1,2,3,4]
#334
#64
#10
total = reduce(lambda a,b : a+b, nums)
print(total)
eg2.
from functools import reduce
nums=[10,5,22,7]
maxi=reduce(lambda a,b : a if a>b else b, nums)

print(maxi)
-----
from functions import reduce

prices = [250,900,1200,400,1500]

expensive = list(filter(lambda x: x>1000, prices))

total = reduce(lambda a,b : a+b, expensive)
print(total)