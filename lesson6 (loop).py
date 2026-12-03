time = float(input("Enter time in seconds: "))
for distance in range(10, 51, 10):
    speed = distance / time
    print("speed", speed, "m/s", "distance", distance)