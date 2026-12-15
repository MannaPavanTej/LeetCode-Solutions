class Solution:
    def findMiddleIndex(self, nums: List[int]) -> int:
        # t=0
        # for i in nums:
        #     t=t+i
        # ls=0
        # for i in range(0,len(nums)):
        #     rs=t-ls-nums[i]
        #     if ls==rs:
        #         return i
        #     ls+=nums[i]
        # return -1
        ls=0
        ts=sum(nums)
        for i , num in enumerate(nums):
            ts -= num
            if ts==ls:
                return i
                break
            ls += num
        return -1