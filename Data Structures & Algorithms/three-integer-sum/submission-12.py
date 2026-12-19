class Solution:
    def threeSum(self, nums: List[int]) -> List[List[int]]:
        nums = sorted(nums)
        results = set()
        for i_it in range(len(nums)-2):
            i = nums[i_it]
            j_it = i_it + 1
            k_it = len(nums)-1
            while j_it < k_it:
                j = nums[j_it]
                k = nums[k_it]
                s = i + j + k
                if s > 0:
                    k_it -= 1
                elif s < 0:
                    j_it += 1
                else:
                    results.add(tuple(sorted([i,j,k])))
                    k_it -= 1
                    j_it += 1
        return [list(res) for res in results]
