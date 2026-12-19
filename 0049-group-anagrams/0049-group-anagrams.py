class Solution:
    def groupAnagrams(self, strs: list[str]) -> list[list[str]]:
        # sol - 1:
        # if we sort every string then the anagram will be the same strings and then we can put them together in hashmap

        # hashmap = {"aet": ["eat", "tea", "ate"], "ant": ["tan", "nat"], "abt": ["bat"]}  something like this

        # TC - m.nlog(n) , SC - m.n

        # hashmap = {}

        # for s in strs:

        #     key = "".join(sorted(s))

        #     if key not in hashmap:
        #         hashmap[key] = []

        #     hashmap[key].append(s)

        # return list(hashmap.values())

        # sol - 2:
        # if we count character in every string and put in hashmap and then compare the maps it will be more efficient

        # TC - (m.n)
        
        hashmap = {}

        for word in strs:

            count = [0] * 26  # a ..z

            for c in word:
                index = ord(c) - ord("a")
                count[index] += 1

            key = tuple(count)
            # Python lists cannot be dictionary keys because they are mutable.
            # Tuples are immutable, so they can be used as dictionary keys.

            if key not in hashmap:
                hashmap[key] = []

            hashmap[key].append(word)

        return list(hashmap.values())


