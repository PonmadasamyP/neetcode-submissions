class Solution:
    def isPowerOfTwo(self, n: int) -> bool:
        if n<0:
            return False
        a=bin(n)[2:]
        if int(a[::-1])==1:
            return True
        return False