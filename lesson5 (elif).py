temperature = float(input("Enter the temperature in Celsius: "))
if temperature > 100:
    print("steam")
elif temperature < 0:
    print("ice")
else:
    print("water")