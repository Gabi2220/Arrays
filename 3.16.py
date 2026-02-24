def occur(number, array):
    for x in array:
        if x == number:
            return True
    return False


arr = [15, 38, 7, 23, 14]
number = int(input("Number: "))

print("Array:", end=" ")
for x in arr:
    print(x, end=" ")
print()

if occur(number, arr):
    print("Result: number", number, "appears in the array")
else:
    print("Result: number", number, "does not appear in the array")
