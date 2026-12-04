class Solution:
    def permute(self, nums: List[int]) -> List[List[int]]:
        res, cur = [], []
        used = set()

        def dfs():
            if len(cur) == len(nums):
                res.append(cur[:])
                return
            for n in nums:
                if n in used:
                    continue
                cur.append(n)
                used.add(n)
                dfs()
                cur.pop(-1)
                used.remove(n)
        dfs()
        return res
            

        