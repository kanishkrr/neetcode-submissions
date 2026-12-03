from collections import defaultdict
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        visiting = set()
        done = set()

        graph = defaultdict(list)

        for prereq in prerequisites:
            graph[prereq[1]].append(prereq[0])
        
        def dfs(key):
            
            if key in visiting:
                return False
            
            if key in done:
                return True

            visiting.add(key)

            for value in graph[key]:
                if not dfs(value):
                    return False

            visiting.remove(key)
            done.add(key)

            return True

        for prereq in prerequisites:
            if not dfs(prereq[1]):
                return False

        return True
            