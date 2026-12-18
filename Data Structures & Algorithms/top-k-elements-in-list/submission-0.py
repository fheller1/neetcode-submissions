class Solution:
    def topKFrequent(self, nums: List[int], k: int) -> List[int]:
        counts = defaultdict(int)
        for num in nums:
            counts[num] += 1
        counts_list = [[] for _ in range(len(nums)+1)]
        for key, val in counts.items():
            counts_list[val].append(key)
        return [x for group in counts_list[::-1] for x in group][:k]
