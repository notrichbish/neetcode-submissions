class Solution:
    def combinationSum2(self, candidates: List[int], target: int) -> List[List[int]]:
        candidates.sort()
        print(candidates)
        res, cur = [], []

        def dfs(i, total):
            if total == target: 
                res.append(cur[:])
                return
            if i >= len(candidates) or total > target:
                return
            cur.append(candidates[i])
            #print("i:",i, " cur: ", cur, " total: ", total)
            dfs(i + 1, total + candidates[i])
            cur.pop()
            while i + 1 < len(candidates) and candidates[i] == candidates[i+1]:
                i+=1
            dfs(i+1, total)
        dfs(0,0)
        return res