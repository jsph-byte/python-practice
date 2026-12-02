print("unit converter.")
print("1.°C to °F")
print("2.mm to in")
print("3.N to lbf")
print("4.kg to lb")
choice = input("choose between 1-4: ")
value = float(input("enter the value: "))
if choice == "1":
    result = (value * 9/5 )+ 32
    print("result:", round(result, 2))
elif choice == "2":
    result = value / 25.4
    print("result:", round(result, 2))
elif choice == "3":
    result = value / 4.44822
    print("result:", round(result, 2))
elif choice == "4":
    result = value * 2.20462
    print("result:", round(result, 2))
else:
    print("invalid choice")
