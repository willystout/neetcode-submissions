class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        numSet = set(nums)
        res = 0
        for n in numSet:
            if n - 1 not in numSet:
                i = 0
                while n + i in numSet:
                    i += 1
                res = max(res, i)
        return res

