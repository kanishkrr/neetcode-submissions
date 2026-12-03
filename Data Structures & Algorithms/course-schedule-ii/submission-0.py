from collections import defaultdict

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        v = set()
        d = set()
        c = defaultdict(list)
        order = []

        for p in prerequisites:
            c[p[1]].append(p[0])

        def dfs(k):
            if k in v:
                return False

            if k in d:
                return True

            v.add(k)

            for vv in c[k]:
                if not dfs(vv):
                    return False

            v.remove(k)
            d.add(k)
            
            order.append(k)

            return True

        
        for i in range(numCourses):
            if not dfs(i):
                return []

        return order[::-1]
            
        