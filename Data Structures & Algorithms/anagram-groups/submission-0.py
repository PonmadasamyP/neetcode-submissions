class Solution:
    def groupAnagrams(self, s: List[str]) -> List[List[str]]:
        d={}
        for i in s:
            if ("".join(sorted(i))) in d:
                d[("".join(sorted(i)))].append(i)
            else:
                d[("".join(sorted(i)))]=[i]
        return list(d.values())