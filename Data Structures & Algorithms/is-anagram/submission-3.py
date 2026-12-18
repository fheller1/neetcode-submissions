class Solution:
    def isAnagram(self, s: str, t: str) -> bool:
        s_chars = defaultdict(int)
        t_chars = defaultdict(int)
        for sc in s:
            s_chars[sc] += 1
        for tc in t:
            t_chars[tc] += 1
        for c,count in s_chars.items():
            if t_chars[c] != count:
                return False
        for (c,count) in t_chars.items():
            if s_chars[c] != count:
                return False
        return True
