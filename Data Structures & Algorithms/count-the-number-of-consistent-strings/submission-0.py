class Solution:
    def countConsistentStrings(self, allowed: str, words: List[str]) -> int:
        
        ald = set(list(allowed))
        res = 0
        for word in words:
            flag = True
            for ch in word:
                if ch not in ald:
                    flag = False
                    break
            res += 1 if flag else 0
        return res
