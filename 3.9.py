arr = [15, 8, 31, 47, 2, 19]

i = 0
total = 0

while i < len(arr):
    total += arr[i]
    i += 1

avg = total / len(arr)

print("Array:", arr)
print("Average:", avg)
