class Solution:
    def longestConsecutive(self, nums: list[int]) -> int:
        # we will put all the numbers in set and then iterate on it and cheak if the i-1 does not exit in set then it is the starting number of the sequence then we will use while loop for the reset of the chain and update the max_len after while break.

        # we will iterate on set instead of array so that we do not need to do cheak for the repeated number 

        new_set = set(nums)
        max_len = 0


        for i in new_set:
            if (i-1) not in new_set:
                len = 0
                while (i + len) in new_set:
                    len += 1
                max_len = max(max_len, len)
        
        return max_len