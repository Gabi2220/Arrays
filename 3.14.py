def bubblesort(array):
    n = len(array)

    for i in range(n):
        for j in range(0, n - i - 1):
            if array[j] > array[j + 1]:
                array[j], array[j + 1] = array[j + 1], array[j]

    return array


a = [5, 2, 9, 1]
b = [10, -3, 7, 4, 0]
c = [3, 3, 2, 1]

print("Before:", a, "After:", bubblesort(a))
print("Before:", b, "After:", bubblesort(b))
print("Before:", c, "After:", bubblesort(c))
