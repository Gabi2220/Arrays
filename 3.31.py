def create_2d_arr(x, y):
    return [[0 for i in range(y)] for j in range(x)]

arr = create_2d_arr(3, 5)

for row in arr:
    for val in row:
        print(val, end=" ")
    print()
