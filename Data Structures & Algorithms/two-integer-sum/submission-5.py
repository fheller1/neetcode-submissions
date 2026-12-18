class Solution:
    def twoSum(self, nums: List[int], target: int) -> List[int]:
        map = {}
        for i_idx, i in enumerate(nums):
            j = target - i
            print(j)
            if j in map:
                j_idx = map[j]
                return [i_idx, j_idx] if i_idx < j_idx else [j_idx, i_idx]
            map[i] = i_idx
