class Solution:
    def productExceptSelf(self, nums: List[int]) -> List[int]:
        prefix = [1,]
        suffix = [1,]
        for i in range(len(nums)-1):
            prefix.append(prefix[i] * nums[i])
            suffix.append(suffix[i] * nums[-i-1])
        
        return [p * s for p, s in zip(prefix, suffix[::-1])]
