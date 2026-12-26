class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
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


        

        