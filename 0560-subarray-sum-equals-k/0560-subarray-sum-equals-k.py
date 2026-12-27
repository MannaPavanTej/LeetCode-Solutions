class Solution:
    def subarraySum(self, nums: List[int], k: int) -> int:
        pre={0:1}
        curr=0
        count=0
        for num in nums:
            curr+=num
            if curr-k in pre:
                count+=pre[curr-k]
            pre[curr]=pre.get(curr,0)+1
        return count