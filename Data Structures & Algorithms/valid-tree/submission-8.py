class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:

        #a tree is valid if every node is connected AND there is no cycle
        #we start by establishing the adjacency list, and we do it both ways since its undirected
        #for undirected graphs, we only need one visited set - however through DFS we pass a prev node to ensure that we don't go to nodes that we came from
        #two parts --> no cycles, and every list is connected
        #for DFS, we check if the node is in visited (return True if it is) and then add it into visited
        #then search through neighbors, as long as they are not prev --> cycle through them (return False if cycle)
        #return True at the end of the function
        #if DFS returns true, there are no cycles
        #if the length of visited is the amount of nodes, then it is fully connected


        adjList = defaultdict(list)
        for edge in edges:
            adjList[edge[0]].append(edge[1])
            adjList[edge[1]].append(edge[0])

        visited = set()

        def dfs(node, prev):
            if node in visited:
                return False
            visited.add(node)
            for neighbor in adjList[node]:
                if neighbor != prev:
                    if not dfs(neighbor, node):
                        return False
            return True
        
        if not dfs(0, -1):
            return False
        elif len(visited) != n:
            return False

        return True


        

        