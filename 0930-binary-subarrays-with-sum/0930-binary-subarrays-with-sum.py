class Solution:
    def numSubarraysWithSum(self, nums: list[int], goal: int) -> int:
        pre={0:1}
        curr=0
        count=0
        for num in nums:
            curr+=num
            if curr-goal in pre:
                count+=pre[curr-goal]
            pre[curr]=pre.get(curr,0)+1
        return count