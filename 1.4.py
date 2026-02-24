# Prints some array elements
#
arr = [2, 3, 7, 5, 4]

print(arr)
print("Number of elements:", len(arr))
print("First value:", arr[0])
print("Second value:", arr[1])
print("Last value:", arr[len(arr)-1])
print("Second last value:", arr[len(arr)-2])  # bez ujemnych indeksów
print("Sum of first and last value:", arr[0] + arr[len(arr)-1])
print("Average value:", sum(arr) / len(arr))

print("Values:", end=" ")
for x in arr:
    print(x, end=" ")
print()
