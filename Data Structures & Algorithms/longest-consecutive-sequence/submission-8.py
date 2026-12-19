class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        if len(nums) == 0:
            return 0
        conseq = {}
        for num in nums:
            if num in conseq:
                continue
            c = 1
            if num-1 in conseq:
                c += conseq[num-1]
            if num+1 in conseq:
                c += conseq[num+1]
            conseq[num] = c
            if num-1 in conseq:
                conseq[num - conseq[num-1]] = c
            if num+1 in conseq:
                conseq[num+ conseq[num+1]] = c
        return max(conseq.values())
