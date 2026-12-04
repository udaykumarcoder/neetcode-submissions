class Solution:
    def minEnd(self, n: int, x: int) -> int:
        ans = x
        k = n - 1
        bit = 0

        while k:
            if (x & (1 << bit)) == 0:
                ans |= (k & 1) << bit
                k >>= 1

            bit += 1

        return ans