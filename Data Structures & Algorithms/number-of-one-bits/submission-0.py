class Solution:
    def hammingWeight(self, n: int) -> int:
        
        res = 0

        temp = n
        while temp:
            res += 1
            temp = temp & (temp - 1)
        return res