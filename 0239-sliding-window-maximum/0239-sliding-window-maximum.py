
from collections import deque

class Solution:
    def maxSlidingWindow(self, nums: list[int], k: int) -> list[int]:

        dq = deque()  # Store indices
        result = []

        l = 0

        for r in range(len(nums)):

            # Remove elements outside the window
            if dq and dq[0] < l:
                dq.popleft()

            # Maintain decreasing order
            while dq and nums[dq[-1]] < nums[r]:
                dq.pop()

            # Add current index
            dq.append(r)

            # Window size is k
            if r + 1 >= k:
                result.append(nums[dq[0]])
                l += 1

        return result
