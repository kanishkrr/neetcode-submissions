from collections import defaultdict
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        visiting = set()
        done = set()
        courses = defaultdict(list) #list of each course, and all of the courses that it points to

        # if there is a cycle, then we have a problem and return False

        if not prerequisites: 
            return True

        for p in prerequisites:
            courses[p[1]].append(p[0])

        def dfs(key):

            if key in visiting:
                return False

            if key in done:
                return True

            visiting.add(key)

            for k in courses[key]:
                if not dfs(k):
                    return False

            visiting.remove(key)
            done.add(key)

            return True

        for p in prerequisites:
            if not dfs(p[1]):
                return False

        return True

