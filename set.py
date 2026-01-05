tuple
trip_summary=("ubergo","chennai","airport","450.00","completed")
print(trip_summary)
print(trip_summary[1])

('ubergo', 'chennai', 'airport', '450.00', 'completed')
chennai


** Process exited - Return Code: 0 **
for item in trip_summary:
    print(item)
ubergo
chennai
airport
450.00
completed

** Process exited - Return Code: 0 **
----SET
my_set={1,2,3}
print(my_set)
my_set.discard(8) # to remove the data safely
----
dictionary
it is a paired key value data structure, most powerful data structure.
eg.
trip = {
    "trip_id": "UB12345",
    "pickup": "chennai central",
    "drop": "ambur",
    "fare": "9999",
    "driver": "bat",
    "status": "completed"}
print(trip)
print(trip["drop"]) 
print(trip.get("fare")) #to get the data safely if theres no data it will return none and not error.
print(trip.keys())
print(trip.values())
  
    
