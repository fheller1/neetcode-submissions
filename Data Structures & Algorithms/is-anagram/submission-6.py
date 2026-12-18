class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_counts = defaultdict(int)
        t_counts = defaultdict(int)
        for sc in s:
            s_counts[sc] += 1
        for tc in t:
            t_counts[tc] += 1
        return s_counts == t_counts