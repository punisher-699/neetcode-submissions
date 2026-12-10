class Solution:
    def lengthOfLastWord(self, s: str) -> int:
        *temp, last = s.split()
        return len(last)