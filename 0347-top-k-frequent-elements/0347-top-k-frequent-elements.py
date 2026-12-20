class Solution:
    def topKFrequent(self, nums: list[int], k: int) -> list[int]:

        # we will create a counter map and then do bucket sort, we will put count value as index and value as list of  number with same ocuurence and start taking the highest occuring number from back

        # TC - n, SC - n

        count = {}
        freq = [[] for i in range(len(nums) + 1)]

        for n in nums:
            count[n] = 1 + count.get(n, 0)

        for n, c in count.items():
            freq[c].append(n)

        res = []

        for i in range(len(freq) - 1, 0, -1):
            for n in freq[i]:
                res.append(n)
                if len(res) == k:
                    return res

        
