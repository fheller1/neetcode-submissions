class Solution:

    def encode(self, strs: List[str]) -> str:
        if strs == []:
            return ""
        lens = []
        for s in strs:
            lens.append(str(len(s)))
        return "-".join(lens) + "-" + "".join(strs)

    # TODO improve this to O(m) instead of O(mn)
    def decode(self, s: str) -> List[str]:
        if s == "":
            return []
        lens = []
        while(True):
            splits = s.split('-')
            lens.append(int(splits[0]))
            s = "-".join(splits[1:])
            # To handle '-' being present in the encoded strings
            if len(s) == sum(lens):
                break
        
        result = []
        for l in lens:
            result.append(s[:l])
            s = s[l:]
        return result
