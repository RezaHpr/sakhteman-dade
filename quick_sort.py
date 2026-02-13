def partition(A, low, high):
    pivot = A[high]
    i = low - 1
    for j in range(low, high):
        if A[j] < pivot:
            i += 1
            A[i], A[j] = A[j], A[i]

    A[i + 1], A[high] = A[high], A[i + 1]
    return i + 1


def quick(A, low, high):
    if len(A) > 1:
        # pi عنصر میانه وسط
        pi = partition(A, low, high)
        quick(A, low, pi - 1)
        quick(A, pi + 1, high)


# T(n) = 2T(n/2) + O(n)
#          O(n)
# |--------------------|
#       O(nlogn)


# worst case: O(n^2)
# best case: O(nlogn)
# مسئله اساسی
