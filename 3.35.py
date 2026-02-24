arr = [
    [1, 2, 3, 4, 5],
    [6, 7, 8, 9, 0],
    [5, 4, 3, 2, 1]
]

print("Before:")
for row in arr:
    print(row)

for i in range(len(arr)):
    arr[i][0], arr[i][len(arr[i]) - 1] = arr[i][len(arr[i]) - 1], arr[i][0]

print("After:")
for row in arr:
    print(row)
