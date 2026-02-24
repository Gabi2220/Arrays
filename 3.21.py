arr = [2.5, 7.1, 3.3, 10.0, 4.8, 6.6]
x = float(input("Enter value: "))

count = 0
for val in arr:
    if val > x:
        count += 1

print("Array:", arr)
print("Elements greater than", x, ":", count)
