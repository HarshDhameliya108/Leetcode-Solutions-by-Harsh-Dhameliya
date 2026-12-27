
class Solution:
    def minWindow(self, s: str, t: str) -> str:

        if not t or not s:
            return ""

        count_t = {}

        for c in t:
            count_t[c] = 1 + count_t.get(c, 0)

        need = len(count_t)
        have = 0

        window = {}

        res = [-1, -1]
        res_len = float("inf")

        l = 0

        for r in range(len(s)):

            c = s[r]
            window[c] = 1 + window.get(c, 0)

            if c in count_t and window[c] == count_t[c]:
                have += 1

            while have == need:

                # Update minimum window
                if (r - l + 1) < res_len:
                    res = [l, r]
                    res_len = r - l + 1

                # Remove left character
                window[s[l]] -= 1

                if (s[l] in count_t and
                    window[s[l]] < count_t[s[l]]):
                    have -= 1

                l += 1

        l, r = res

        return s[l:r+1] if res_len != float("inf") else ""
