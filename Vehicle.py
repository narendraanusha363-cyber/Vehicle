vehicle_number = input("Enter vehicle number:")
vehicle = input("Enter the vehicle type:")
hours = int(input("Enter parking hours:"))

if vehicle == "two-wheeler":
  fee = hours*20
if vehicle == "four-wheeler":
  fee = hours*50
if vehicle == "heavy-vehicle":
  fee = hours*100

print("Vehicle number:", vehicle_number)
print("Vehicle type:", vehicle)
print("Parking hours:", hours)
print("Parking fees:", fee)

