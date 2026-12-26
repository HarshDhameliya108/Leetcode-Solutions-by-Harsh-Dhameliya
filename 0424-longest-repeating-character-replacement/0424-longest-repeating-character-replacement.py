class Solution:
    def characterReplacement(self, s: str, k: int) -> int:

        # # to solve this we will create 2 pointer and map for the freq count, we will count the freq and cheak if the length of window - max freq is greater then k then we will devrese the left pointer count and increase the left pointer the cheak the max_res

        # res = 0
        # count = {}

        # l=0
        # for r in range(len(s)):
        #     count[s[r]] = 1 + count.get(s[r], 0)

        #     while (r-l+1) - max(count.values()) > k:
        #         count[s[l]] -= 1
        #         l += 1

        #     res = max(res, r-l+1)

        # return res

        # we can have better soulution from this if we just compare with the max_freq and and update max_freq if the value of count increase then max_freq because then only it will affect our result

        
        res = 0
        count = {}

        l=0
        max_freq = 0
        for r in range(len(s)):
            count[s[r]] = 1 + count.get(s[r], 0)
            max_freq = max(max_freq, count[s[r]])

            while (r-l+1) - max_freq > k:
                count[s[l]] -= 1
                l += 1

            res = max(res, r-l+1)

        return res