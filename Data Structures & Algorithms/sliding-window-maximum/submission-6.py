class Solution:
    def maxSlidingWindow(self, nums: List[int], k: int) -> List[int]:
        q = collections.deque()
        output = []

        for r in range(len(nums)):

            # Remove smaller elements
            while q and nums[q[-1]] < nums[r]:
                q.pop()

            q.append(r)

            # Remove elements outside window
            if q[0] <= r - k:
                q.popleft()

            # Store maximum
            if r >= k - 1:
                output.append(nums[q[0]])

        return output