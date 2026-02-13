def selection(A):
    for i in range(len(A) - 1):
        min = A[i]
        k = i
        for j in range(i + 1, len(A)):
            if min > A[i]:
                min = A[j]  # (n(n-1))/2
                k = j  # (n(n-1))/2
        A[i], A[k] = A[k], A[i]  # n -1


# F(n) = 3n-3+n^2-n = n^2+2n-3  time order -> (n^2)
