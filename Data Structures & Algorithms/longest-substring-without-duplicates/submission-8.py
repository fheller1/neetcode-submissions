class Solution:
    def lengthOfLongestSubstring(self, s: str) -> int:
        longest = 0
        counts = defaultdict(int)

        i = 0
        for j in range(len(s)):
            counts[s[j]] += 1
            while counts[s[j]] > 1:
                counts[s[i]] -= 1
                i += 1
            longest = max(j-i+1, longest)
            
        return longest
