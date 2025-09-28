def search_insert_position(nums, target):
    left = 0
    right = len(nums)-1

    while left <= right:
        mid = (left + right) // 2

        if target > nums[mid]:
            left = mid + 1
        else:
            right = mid - 1

    return left


nums = [1,3,5,6]
target = 0

print(search_insert_position(nums, target))
