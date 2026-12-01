def min_num(nums):
    min_num = nums[0]

    for n in nums:
        if n < min_num:
            min_num = n

    return min_num


def max_number(nums1):
    max_num = nums1[0]

    for n in nums1:
        if n > max_num:
            max_num = n

    return max_num


def find_occurrances(nums2,target):
    cnt = 0

    for n in nums2:
        if n == target:
            cnt = cnt + 1

    return cnt
