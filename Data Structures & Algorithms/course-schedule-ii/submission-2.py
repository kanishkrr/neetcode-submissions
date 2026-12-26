from collections import defaultdict

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:
        adjList = defaultdict(list)
        for edge in prerequisites:
            adjList[edge[1]].append(edge[0])
        
        visiting, done = set(), set()
        res = []

        def dfs(node):
            if node in visiting:
                return False
            
            if node in done:
                return True

            visiting.add(node)
            for n in adjList[node]:
                if not dfs(n):
                    return False
            
            visiting.remove(node)
            done.add(node)
            res.append(node)
            return True

        for i in range(numCourses):
            dfs(i)
        
        return res[::-1] if len(done)==numCourses else []

