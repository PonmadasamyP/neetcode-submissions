class Solution:
    def isPowerOfFour(self, n: int) -> bool:
        if n<=0:
            return False
        a=bin(n)[2:]
        if int(a[::-1])==1 and a.count("0")%2==0:
            return True
        return False