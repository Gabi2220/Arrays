def identity_matrix(n):
    m = [[0 for i in range(n)] for j in range(n)]
    for i in range(n):
        m[i][i] = 1
    return m

def print_2d(m):
    for row in m:
        for val in row:
            print(val, end=" ")
        print()

print_2d(identity_matrix(3))
print()
print_2d(identity_matrix(5))
print()
print_2d(identity_matrix(8))
