class Solution:
    def groupAnagrams(self, strs: List[str]) -> List[List[str]]:

        sublists = defaultdict(list)

        for string in strs:
            sublists["".join(sorted(string))].append(string)

        res = []

        for k, v in sublists.items():
            res.append(v)

        return res