arr = [[-38, 19], [5, 40], [-7, 11], [29, 16]]

min_val = arr[0][0]
max_val = arr[0][0]

min_pos = (1, 1)
max_pos = (1, 1)

for i in range(len(arr)):
    for j in range(len(arr[i])):
        if arr[i][j] < min_val:
            min_val = arr[i][j]
            min_pos = (i + 1, j + 1)
        if arr[i][j] > max_val:
            max_val = arr[i][j]
            max_pos = (i + 1, j + 1)

print("Min:", min_val, "Position:", min_pos)
print("Max:", max_val, "Position:", max_pos)
