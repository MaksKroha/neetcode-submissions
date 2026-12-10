class Solution:
    def countSubstrings(self, s: str) -> int:
        res = 0
        for i in range(len(s) * 2):
            if i / 2 > i // 2:
                left, right = i//2, i//2+1
            else:
                left, right = i//2, i//2
            
            while left >= 0 and right < len(s) and s[left] == s[right]:
                res += 1

                left -= 1
                right += 1
        return res            

                    
