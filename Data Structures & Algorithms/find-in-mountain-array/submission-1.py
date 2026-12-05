
class Solution:
    def findInMountainArray(self, target: int, mountainArr: 'MountainArray') -> int:

        n = mountainArr.length()

        # 1. Find peak index
        l, r = 0, n - 1

        while l < r:
            mid = (l + r) // 2

            if mountainArr.get(mid) < mountainArr.get(mid + 1):
                l = mid + 1
            else:
                r = mid

        peak = l

        # 2. Binary search (ascending or descending)
        def binary_search(l, r, ascending):

            while l <= r:
                mid = (l + r) // 2
                value = mountainArr.get(mid)

                if value == target:
                    return mid

                if ascending:
                    if value < target:
                        l = mid + 1
                    else:
                        r = mid - 1

                else:
                    if value < target:
                        r = mid - 1
                    else:
                        l = mid + 1

            return -1

        # 3. Search left (ascending) side first
        result = binary_search(0, peak, True)

        if result != -1:
            return result

        # 4. Search right (descending) side
        return binary_search(peak + 1, n - 1, False)
