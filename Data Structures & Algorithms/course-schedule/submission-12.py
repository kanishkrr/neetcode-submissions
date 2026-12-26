from collections import defaultdict
class Solution:
    def canFinish(self, numCourses: int, prerequisites: List[List[int]]) -> bool:

        #key idea is that this is a directed graph
        #we want to detect whether a cycle exists or not 
        #build out the adjacency list first
        #in order to detect cycles, we run dfs for every single element
        #we use 2 sets - visiting (tracks which nodes we are currently on) - and done (which nodes we have reached the end)
        #if our node is in visiting, we return false, if its in done, then we return true
        #for every single neighbor, we run dfs and if it returns false we return false
        #remove the node from visiting and add to done at the end, and also return True 
        #run dfs for every single element, if a cycle is detected then it won't add to done
        #at the end, we return true if we are able to reach every node (take every course) and this is represented by the length of done set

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
            

