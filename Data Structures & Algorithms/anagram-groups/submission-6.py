class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:
        output_id = {}
        output = []
        for s in strs:
            if str(sorted(s)) in output_id:
                output[output_id[str(sorted(s))]].append(s)
            else:
                output_id[str(sorted(s))] = len(output)
                output.append([s])
        return output
