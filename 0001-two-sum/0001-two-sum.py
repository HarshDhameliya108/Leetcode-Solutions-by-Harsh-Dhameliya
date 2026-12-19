class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:

        # sol -1 :-

        # if we cheak each element with the remaining element and find if sum = target then return index of both 

        # TC - n^2 , SC - 1

        # for i in range(len(nums)):
        #     for j in range(1, len(nums)):
        #         if nums[i] + nums[j] == target:
        #             return [i, j]

        # sol - 2 :-

        # we can use dict or hashmap to store value as key and their index that are visited at which index and check if target - num[i] exist in the map then return both index

        hashmap = {} # val : idx
 
        for i in range(len(nums)):
            complement = target - nums[i]  # i have use complement to cheak in hashmap with "in" instead of direct doing hashmap[complement] because it can return 0 for 1 index value and if treats as False
            if complement in hashmap:
                return [hashmap[complement], i]

            hashmap[nums[i]] = i

