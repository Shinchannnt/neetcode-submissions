class Solution:
    def longestCommonPrefix(self, strs: List[str]) -> str:
        prefix=""
        strs=sorted(strs)
        first=strs[0]
        for a in range(len(first)):
            for s in strs:
                if a<len(s) and first[a]!=s[a]:
                    return prefix
                if s=="":
                    return ""
            prefix=prefix+first[a]
        return prefix