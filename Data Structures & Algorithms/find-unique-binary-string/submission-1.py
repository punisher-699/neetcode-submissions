class Solution:
    def findDifferentBinaryString(self, nums: List[str]) -> str:
        
        n = len(nums)

        hset = set(nums)
        for i in range(n):
            temp = int(num) & (1 << i)
            if temp not in hset:
                return str(temp)
        return ""
        
