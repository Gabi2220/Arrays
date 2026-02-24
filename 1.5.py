arr = [1, 2, 3, 4, 5]

print("Array:", arr)

# odejmij jeden od pierwszego
arr[0] -= 1
print("Array:", arr)

# zwiększ ostatni o 4
arr[len(arr)-1] += 4
print("Array:", arr)

# pomnóż środkowy przez 2
middle_index = len(arr) // 2
arr[middle_index] *= 2
print("Array:", arr)
