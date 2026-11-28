class Solution:
    def minSubArrayLen(self, target: int, nums: List[int]) -> int:
        
        res = float('inf')
        l = 0
        csum = 0
        for r in range(len(nums)):

            csum += nums[r]
            while l <= r and csum >= target:
                res = min(res, (r - l + 1))
                csum -= nums[l]
                l += 1
        return res if res != float('inf') else 0