def area(length, width):
    return length * width
print(area(4, 5))
reading = [180, 220, 260, 240, 300]
def checked_part(value):
    if value <= 250:
        return "passed"
    else:
        return "failed"
for value in reading:
    print(value, ":", checked_part(value))