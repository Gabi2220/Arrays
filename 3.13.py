arr1 = [4, 36, 12, 28, 9, 44, 5]
arr2 = [5, 1, 36]

print("Result:", end=" ")
for x in arr1:
    if x not in arr2:
        print(x, end=" ")
print()
