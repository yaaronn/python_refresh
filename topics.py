input
a=input('enter number one:')
b=input('enter nmber two:')
print(a+b)
enter number one: 1
enter number two: 2
12
a=int(input('enter number one:'))
b=int(input('enter nmber two:'))
print(a+b)
enter number one: 1
enter number two: 2
3
string manipulation
driver_name = 'yeshW'
print(driver_name.lower())
print(driver_name.upper())
print(driver_name.capitalize())
--
mobile = '8807601733'
masked =mobile[:2]
mask=mobile[-2:]
hide=mobile[:2]+'******'+mobile[-2:]
print(masked)
print(mask)
print(hide)
--
formatting
song = "shape OF you"
artist = "yesh A"
formatted=f"{song.title()}-{artist.title()}"
print(formatted)
--
location="chennai"
fixed_location=location.replace("chennai","ambur")
print(fixed_location)
--
message="your uber booking id is: UB12345.please keep it safe"
booking_id=message.split(":")[1].split(".")[0].strip()
print(booking_id)
UB12345
--
promo_message="use zomato100 to get offer on your first order"
if "zomato100" in promo_message:
    print("offer applied")
--
feedback="the driver was polite and the ride was smooth"
print("position is:", feedback.find("polite"))
--
name="yesh aaron"
initials= "".join([word[0].upper() for word in name.split()])
print(initials)
--
to clean empty places
dirty_input="   airport  "
clean=dirty_input.strip()
print(clean)
--
to find how many words
word1="the trip was amazing and the car was clean"
word_count=len(word1.split())
print(word_count)

