class Solution:
    def countBits(self, n: int) -> List[int]:
        
        res = []
        for i in range(n + 1):
            temp = i
            cnt = 0
            while temp:
                cnt += 1
                temp &= (temp - 1)
            res.append(cnt)
        return res