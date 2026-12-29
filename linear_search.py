# cook your dish here
list_numbers = [15, 25, 35, 45, 55]
i = 0
target = 100
found = False

for number in list_numbers:
    if number == target:
        print("Found at index:", i)
        found = True
        
        break

    i += 1
if not found:
    print("Target not found")