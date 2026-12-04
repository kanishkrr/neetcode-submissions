from collections import defaultdict

class Solution:
    def findOrder(self, numCourses: int, prerequisites: List[List[int]]) -> List[int]:

        visiting = set()
        done = set()

        links = defaultdict(list)

        order = []

        for pre in prerequisites:
            links[pre[1]].append(pre[0])

        def dfs(key):
            if key in visiting:
                return False

            if key in done:
                return True

            visiting.add(key)

            val = links[key]

            for v in val:
                if not dfs(v):
                    return False

            visiting.remove(key)
            done.add(key)
            order.append(key) #we must return the reverse order

            return True

        for i in range(numCourses):
            if not dfs(i):
                return []

        return order[::-1]



