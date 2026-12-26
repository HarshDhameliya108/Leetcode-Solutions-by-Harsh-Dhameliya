class Solution:
    def checkInclusion(self, s1: str, s2: str) -> bool:

        # we will do count freq in the map for s1 and then we will implement the sliding window for the for every substring of s2 and cheak the freq count and compare it with s1 and if they matches then we will return Ture

        # TC - 26.n

        # count_s1 = {}

        # for s in s1:
        #     count_s1[s] = 1 + count_s1.get(s, 0)

        # l = 0
        # count_s2 = {}
        # for r in range(len(s2)):
        #     count_s2[s2[r]] = 1 + count_s2.get(s2[r], 0)

        #     if (r - l + 1) > len(s1):
        #         count_s2[s2[l]] -= 1

        #         if count_s2[s2[l]] == 0:
        #             del count_s2[s2[l]]

        #         l += 1
                

        #     if count_s2 == count_s1:
        #         return True
            
        # return False

        # we can optimize it if we put the matches counter which will count the character that are matching in both the freq counter if the matches equal to 26 then we will return True, from this we not need to compare freq counter every time and we can make it using array 

        # TC - 26 + n


        if len(s1) > len(s2): return False
        
        s1Count, s2Count = [0] * 26 , [0] * 26
        for i in range(len(s1)):
            s1Count[ord(s1[i]) - ord('a')] += 1
            s2Count[ord(s2[i]) - ord('a')] += 1

        matches = 0
        for i in range(26):
            matches += (1 if s1Count[i] == s2Count[i] else 0)

        l = 0
        for r in range(len(s1), len(s2)):
            if matches == 26 : return True

            index = ord(s2[r]) - ord('a')
            s2Count[index] += 1
            if s1Count[index] == s2Count[index]:
                matches += 1
            elif s1Count[index] + 1 == s2Count[index]:
                matches -= 1

            index = ord(s2[l]) - ord('a')
            s2Count[index] -= 1
            if s1Count[index] == s2Count[index]:
                matches += 1
            elif s1Count[index] - 1 == s2Count[index]:
                matches -= 1
            
            l += 1

        return matches == 26

