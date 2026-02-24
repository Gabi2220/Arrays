def is_subset(a, b):
    for x in a:
        if x not in b:
            return False
    return True

arr1 = [2, 5, 7]
arr2 = [7, 1, 2, 9, 5, 3]

print("Array1:", arr1)
print("Array2:", arr2)
print("Subset:", is_subset(arr1, arr2))
