class Solution:
    def threeSum(self, nums: list[int]) -> list[list[int]]:

        # in this three sum we will enumerate with value and then cheak that if the two pointer two sum thing work for that next values in the array, if sum equal to target then we will appened in res or change the pointer and cheak for them

        res = []
        nums.sort()

        for i, a in enumerate(nums):
            if i > 0 and a == nums[i-1]:
                continue
            
            l, r = i+1, len(nums) - 1
            while l < r :
                threeSum = a + nums[l] + nums[r]
                if threeSum > 0:
                    r -= 1
                elif threeSum < 0:
                    l += 1
                else:
                    res.append([a, nums[l], nums[r]])
                    l += 1
                    while nums[l] == nums[l-1] and l < r:
                        l += 1

                    # [-2,-2,0,0,2,2]
        return res



        