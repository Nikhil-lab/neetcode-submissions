class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        def compare(w1, w2):
            m = min(len(w1), len(w2))
            for i in range(m):
                if w1[i] != w2[i]:
                    return w1[:i]
            return w1[:m]

        prefix = strs[0]
        for s in strs[1:]:
            prefix = compare(prefix, s)
            if not prefix:          # early exit
                break
        return prefix