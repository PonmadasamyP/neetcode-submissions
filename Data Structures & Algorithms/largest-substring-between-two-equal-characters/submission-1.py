class Solution:
    def maxLengthBetweenEqualCharacters(self, s: str) -> int:
        f={}
        m=-1    
        for i,c in enumerate(s):
            if c in f:
                m=max(m,i-f[c]-1)
            else:
                f[c]=i
        return m