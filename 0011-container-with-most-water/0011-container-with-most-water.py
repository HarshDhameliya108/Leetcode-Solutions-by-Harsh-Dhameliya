class Solution:
    def maxArea(self, height: list[int]) -> int:
        # if we create two pointers at both end and cheak the volume of every two heights and increase the pointer which is less in value.

        l, r = 0, len(height) - 1
        max_volume = 0

        while l < r:
            volume = (min(height[l], height[r])) * (r-l)
            max_volume = max(volume, max_volume)
            if height[l] < height[r]:
                l += 1
            else:
                r -= 1

        return max_volume