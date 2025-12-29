def find_duplicates(nums):
    nums.sort()
    duplicates = []

    for i in range(1, len(nums)):
        if nums[i] == nums[i - 1] and nums[i] not in duplicates:
            duplicates.append(nums[i])

    return duplicates


nums = [1, 2, 3, 2, 4, 5, 1, 6]
print(find_duplicates(nums))
