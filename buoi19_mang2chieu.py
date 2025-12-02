n, m = 3, 4

# nhập mảng
a = [[0] * m for _ in range(n)]
b = [1 for _ in range(m) for _ in range(n)]


A = [[1, 2],
     [3, 4]]

B = [[5, 6],
     [7, 8]]

C = [[A[i][j] + B[i][j] for j in range(len(A[0]))]
     for i in range(len(A))]
print(C)
