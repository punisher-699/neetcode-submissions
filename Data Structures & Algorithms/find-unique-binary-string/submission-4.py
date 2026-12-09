class Solution:
    def findDifferentBinaryString(self, nums: List[str]) -> str:
        
        n = len(nums)
        res = ""
        hset = set(nums)

        def dfs(cur):
            if len(cur) > n:
                return
            
            if len(cur) == n:
                if cur not in hset:
                    res = cur
                    return 
                
            dfs(cur + "0")
            dfs(cur + "1")
        return res

        
