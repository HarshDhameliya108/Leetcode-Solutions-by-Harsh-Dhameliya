class Solution:
    def twoSum(self, numbers: list[int], target: int) -> list[int]:

        # we will use two pointer approach for this problem try find the target sum by increaing left pointer and decreasing right pointer unitl we reach to sum.

        l, r = 0, len(numbers)-1

        while l < r :
            if numbers[l] + numbers[r] == target:
                return [l+1, r+1]
            elif numbers[l] + numbers[r] > target:
                r -= 1
            else:
                l += 1