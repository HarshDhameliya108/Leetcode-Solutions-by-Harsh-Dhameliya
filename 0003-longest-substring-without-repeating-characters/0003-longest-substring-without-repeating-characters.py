class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        # in this solution we will use sliding window and cheak element of right in the set and if it is theie then we will start shrinking the window from left

        # TC - n, SC - n

        charSet = set()
        max_len = 0

        l, r = 0,0

        while r < len(s):
            if s[r] in charSet:
                charSet.remove(s[l])
                l += 1
            else:
                charSet.add(s[r])
                max_len = max(max_len, r-l+1)
                r += 1

        return max_len