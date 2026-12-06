class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        prereq = {c: [] for c in range(numCourses)}
        for crs, pre in prerequisites:
            prereq[crs].append(pre)
        
        path = set()

        def dfs(crs):
            if crs in path:
                return False
            if prereq[crs] == []:
                return True
            path.add(crs)

            for pre in prereq[crs]: 
                if not dfs(pre):
                    return False
            path.remove(crs)
            prereq[crs] = []
            return True 
        for c in range(numCourses):
            if not dfs(c):
                return False
        return True