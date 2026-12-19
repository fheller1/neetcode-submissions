class Solution:
    def longestConsecutive(self, nums: List[int]) -> int:
        s = set(nums)
        max_i = 0
        for num in nums:
            if num-1 in s:
                continue
            i = 1
            while num+i in s:
                i += 1
            if i > max_i:
                max_i = i
        return max_i
