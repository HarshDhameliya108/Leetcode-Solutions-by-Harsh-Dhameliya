class Solution:

    # To solve this we can put len and # in fornt of every str and combine then

    """
    @param: strs: a list of strings
    @return: encodes a list of strings to a single string.
    """
    def encode(self, strs):
        # write your code here
        res = ""
        for s in strs:
            res += str(len(s)) + "#" + s
        return res

        
    """
    @param: str: A string
    @return: decodes a single string to a list of strings
    """
    def decode(self, str):
        # write your code here
        res, i = [], 0

        while i < len(str):
            j = i
            while str[j] != "#":
                j+=1
            l = int(str[i:j])
            res.append(str[j+1 : j+1+l])
            i = j + 1 + l

        return res
