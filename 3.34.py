arr = [
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 0],
    [5, 4, 3, 2, 1]
]

print("Before:")
for row in arr:
    print(row)

arr[0], arr[len(arr)-1] = arr[len(arr)-1], arr[0]

print("After:")
for row in arr:
    print(row)
