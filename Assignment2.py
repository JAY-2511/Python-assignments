
Earth_Gravity = 9.81
Moon_Gravity = 1.62

mass = float(input("Enter the mass of the object in kg:"))

earth_weight = mass * Earth_Gravity
moon_weight = mass * Moon_Gravity

print("\nWeight on Earth =",earth_weight,"N")
print("\nWeight on Moon =",moon_weight,"N") 