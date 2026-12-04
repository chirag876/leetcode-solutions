class Solution(object):
    def maxOperations(self, nums, k):
        count = 0
        freq = {}

        for num in nums:
            complement = k - num

            if freq.get(complement, 0) > 0:
                count += 1
                freq[complement] -= 1
            else:
                freq[num] = freq.get(num, 0) + 1

        return count

# sorted two pointer approach
def maxoperations(nums, k):
    nums.sort()  # ascending
    left = 0
    right = len(nums) - 1

    count = 0
    while left < right:
        total = nums[left] + nums[right]

        if total == k:
            count += 1
            left += 1
            right -= 1
        elif total < k:
            left += 1
        else:
            right -= 1
    return count


print(maxoperations([5, 5, 5, 5, 5], 3))
