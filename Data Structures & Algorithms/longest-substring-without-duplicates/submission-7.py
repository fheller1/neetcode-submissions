class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        if s == "":
            return 0

        longest = 1
        counts = defaultdict(int)
        i = 0
        j = 0
        counts[s[i]] += 1
        while j < len(s)-1:
            j += 1
            counts[s[j]] += 1
            while counts[s[j]] > 1:
                counts[s[i]] -= 1
                i += 1
            longest = max(j-i+1, longest)
        return longest
