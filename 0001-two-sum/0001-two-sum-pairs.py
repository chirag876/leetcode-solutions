def twoSum(nums, target):
    """
    :type nums: List[int]
    :type target: int
    :rtype: List[int]
    """

    lst = []
    # lst2 = []
    # Iterate through each element in the list
    for i in range(len(nums)):

        # Compare the current element with the remaining elements
        # to avoid checking the same pair twice
        for j in range(i + 1, len(nums)):

            # Check if the current pair adds up to the target
            if nums[i] + nums[j] == target:
                      lst.append((i,j))
                      # lst2.append([i,j]) # list format
                # Return the indices of the matching pair
    return lst

nums = [1,2,3,4,5]
target = 6
print(twoSum(nums, target))