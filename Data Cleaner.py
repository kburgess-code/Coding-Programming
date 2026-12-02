raw_data = [42, "3.14", True, "error", 100, False, "25", 9.81, "N/A", 0]
numbers = []
strings = []
booleans = []

#print(raw_data)

# Check a single built-in type
#isinstance(42, int)          # True
#isinstance("hello", int)     # False

for i in range(len(raw_data)):

    if isinstance(raw_data[i],bool):
        booleans.append(raw_data[i])

    elif isinstance(raw_data[i],int):
        raw_data[i] = float(raw_data[i])
        numbers.append(raw_data[i])

    elif isinstance(raw_data[i],float):
        numbers.append(raw_data[i])

    elif isinstance(raw_data[i],str):
        strings.append(raw_data[i])

print("Booleans:",booleans)
print("Numbers:",numbers)
print("Strings:",strings)
