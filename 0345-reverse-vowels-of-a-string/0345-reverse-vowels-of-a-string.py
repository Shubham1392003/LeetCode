class Solution:
    def reverseVowels(self, s: str) -> str:
        vo =''
        for ch in s:
            if ch in 'aeiouAEIOU':
                vo+=ch
        
        ans =''
        j=len(vo)-1
        for ch in s:
            if ch in 'aeiouAEIOU':
                ans+=vo[j]
                j-=1
            else:
                ans+=ch
        return ans
        