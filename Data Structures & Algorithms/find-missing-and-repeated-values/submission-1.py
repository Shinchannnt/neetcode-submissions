class Solution:
    def findMissingAndRepeatedValues(self, grid: List[List[int]]) -> List[int]:
        hashmap=set()
        ans=[0,0]
        for rows in grid:
            for num in rows:
                if num in hashmap:
                    ans[0]=num
                else:
                    hashmap.add(num)
        hashmap=sorted(hashmap)
        n=len(grid)*len(grid)
        if n not in hashmap:
            ans[1]=n
        for i in range(1,n+1):
            if i not in hashmap:
                ans[1]=i
        return ans