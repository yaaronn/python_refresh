practise
1.convert celsius to farenhit
def celsius_farehenit(celsius):
    return (celsius * 9/5) + 32
print (celsius_farehenit(25))
output--  77.
2. km to miles
def km_miles(km):
    return (km * 0.621371)
print(km_miles(5)) 
output 3.106.
3. miles to km
def miles_km(miles):
    return (miles * 1.609)
print(miles_km(13.5)) 
output 21.175.
4.swap two variables
def swap_without_temp(a, b):
    return b, a

result = swap_without_temp(5, 10)
print(f"after swapping: a = {result[0]}, b = {result[1]}")
output 10,5