from collections import defaultdict
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:
        if not prerequisites:
            return True

        adjList = defaultdict(list)

        for edge in prerequisites:
            adjList[edge[1]].append(edge[0])
        
        visiting, done = set(), set()
        def dfs(node):
            if node in visiting:
                return False
            
            if node in done:
                return True

            visiting.add(node)

            for neighbor in adjList[node]:
                if not dfs(neighbor):
                    return False

            visiting.remove(node)
            done.add(node)

            return True

        for i in range(numCourses):
            dfs(i)
        
        return len(done) == numCourses
            

