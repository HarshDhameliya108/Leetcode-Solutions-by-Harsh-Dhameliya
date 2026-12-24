class Solution:
    def trap(self, height: list[int]) -> int:
        # s, f = 0,0
        # size = len(height)-1 
        # volume = 0

        # while f < size:
        #     block = 0
        #     while f < size and height[f] < height[s]:
        #         block += height[f]
        #         f += 1
        #     if f < size :
        #         volume += (height[s] * (f - s)) - block
        #     s = f
        #     f += 1

        # return volume


        # this approach doesn't handle decreasing heights properly.


        # we will use two pointer approach and try to find the leftmax and rightmax and store water according to it

        l, r = 0, len(height)-1

        leftMax, rightMax, volume = 0,0,0

        while l < r:
            if height[l] < height[r]:
                if height[l] > leftMax:
                    leftMax = height[l]
                else:
                    volume += leftMax - height[l]
                l += 1 
            else:
                if height[r] > rightMax:
                    rightMax = height[r]
                else:
                    volume += rightMax - height[r]
                r -= 1
            
        return volume
