class Solution:
    def minWindow(self, s: str, t: str) -> str:
        if len(t) > len(s):
            return ""

        count = {}

        for c in t:
            count[c] = count.get(c, 0) + 1

        have = 0
        need = len(count)

        res = [-1, -1]
        resLen = float("inf")

        l = 0

        for r in range(len(s)):

            c = s[r]

            if c in count:
                count[c] -= 1

                if count[c] == 0:
                    have += 1

            while have == need:

                if (r - l + 1) < resLen:
                    res = [l, r]
                    resLen = r - l + 1

                leftChar = s[l]

                if leftChar in count:
                    count[leftChar] += 1

                    if count[leftChar] > 0:
                        have -= 1

                l += 1

        l, r = res

        return s[l:r + 1] if resLen != float("inf") else ""