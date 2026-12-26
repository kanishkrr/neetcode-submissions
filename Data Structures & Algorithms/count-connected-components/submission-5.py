class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:

        #similar to the last problem (valid graph)
        #the main difference is we run dfs for every single number if it is NOT already in the set (then we increment counter by 1)
        #return the count 


        count = 0
        adjList = defaultdict(list)
        for edge in edges:
            adjList[edge[0]].append(edge[1])
            adjList[edge[1]].append(edge[0])

        visited = set()

        def dfs(node, prev):
            if node in visited:
                return
            visited.add(node)
            for nb in adjList[node]:
                if nb != prev:
                    dfs(nb, prev)

        for i in range(n):
            if i not in visited:
                count += 1
                dfs(i, i-1)
        
        return count
    