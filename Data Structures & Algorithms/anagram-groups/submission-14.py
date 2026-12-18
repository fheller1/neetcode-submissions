class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        # O(n)
        def count(s):
            counts = [0] * 26
            for sc in s:
                counts[ord(sc) - 97] += 1
            return tuple(counts)
        
        groups = defaultdict(list)

        for s in strs:
            groups[count(s)].append(s)

        return list(groups.values())
