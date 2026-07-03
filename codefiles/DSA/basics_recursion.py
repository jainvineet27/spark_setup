nums = [3, 1, 2, 4, 1, 5, 2, 6, 4]
n = len(nums)


def merge_sort(nums):
    if len(nums) <= 1 or nums is None:
        return nums

    mid = len(nums)//2
    left_array = nums[:mid]
    right_array = nums[mid:]
    left_sorted = merge_sort(left_array)
    right_sorted = merge_sort(right_array)
    final_array = merge_sorted_arrays(left_sorted, right_sorted)

    return final_array


def merge_sorted_arrays(a, b):
    i, j = 0, 0
    n, m = len(a), len(b)
    res = []
    while i < n and j < m:
        if a[i] <= b[j]:
            res.append(a[i])
            i += 1
        else:
            res.append(b[j])
            j += 1
    if i < n:
        while i < n:
            res.append(a[i])
            i += 1
    if j < m:
        while j < m:
            res.append(b[j])
            j += 1
    # print(res)
    return res


res = merge_sort(nums)
print(res)
