class Solution:
    def missingMultiple(self, nums: List[int], k: int) -> int:
        n = len(nums)
        quick = set(nums)
        i = k
        while i in quick:
            i += k
        return i