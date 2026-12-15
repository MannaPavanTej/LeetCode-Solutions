class Solution:
    def pivotIndex(self, nums: list[int]) -> int:
        ls=0
        ts=sum(nums)
        for i, num in enumerate(nums):
            ts -= num
            if ls==ts:
                return i
                break
            ls += num
        return -1