def merge(A):
    if len(A) > 1:
        mid = len(A) // 2
        left = A[:mid]
        right = A[mid:]
        merge(left)
        merge(right)
        i = j = k = 0
        while i < len(left) and j < len(right):
            if left[i] < right[j]:
                A[k] = left[i]
                i += 1
                k += 1
            else:
                A[k] = right[j]
                j += 1
                k += 1
            while i < len(left):
                A[k] = left[i]
                k += 1
                i += 1
            while j < len(right):
                A[k] = right[j]
                k += 1
                j += 1


# چون تابع بازگشتی است بر اساس تی ان آن را مینویسیم

# time order = T(n) = 2T(n/2) +             3n + 4
#             n^(log22) = n^1 = O(n)             O(n)
#                                O(nlogn)  اوردر کل مرژ سورت در هر حالت

# قضیه اساسی میگوید اوردر زمانی هر کدام از جملات را باید جداگانه حساب کرد

#
