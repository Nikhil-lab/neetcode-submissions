class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        
        #just take small word and biggest word, compare
        m = min(strs)
        M = max(strs)

        res = ""

        for i in range(len(m)):
            if m[i] == M[i]:
                res += m[i]
            else:
                break
        
        return res