stress = [180, 220, 260, 240, 300]
for value in stress:
    if value <= 250:
        result = "passed"
    else:
        result = "failed"
    print(value, ":", result)
print("Highest:", max(stress))
print("Lowest:", min(stress))
print("Average:", sum(stress) / len(stress))
print("Sorted:", sorted(stress))