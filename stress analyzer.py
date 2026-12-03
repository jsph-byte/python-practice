readings = [180, 220, 260, 240, 300, 150]
def check_part(stress):
    if stress <= 250:
        return "passed"
    else:
        return "failed"
for stress in readings:
    print(stress, ":", check_part(stress))
print("highest :", max(readings))
print("average :", sum(readings) / len(readings))
