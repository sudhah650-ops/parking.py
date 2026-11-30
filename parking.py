print ("Parking System")
type = input ("Enter Vehicle Type (Two/Four/Heavy): ")
hours = int (input ("Enter Hours: "))
if type == "Two":
    fee = hours * 20
elif type == "Four":
    fee = hours * 50
else:
    fee = hours * 100
print ("Vehicle Type:", type)
print ("Hours:", hours)
print ("Fee:", fee)


