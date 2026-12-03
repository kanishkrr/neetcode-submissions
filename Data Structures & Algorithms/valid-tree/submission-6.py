class Solution:
    def validTree(self, n: int, edges: List[List[int]]) -> bool:
        
        if n ==1: 
            return True

        if len(edges)!=n-1:
            return False

        visited = set()

        links = defaultdict(list)

        for edge in edges:
            links[edge[0]].append(edge[1])
            links[edge[1]].append(edge[0])
        
        def dfs(node):
            if node not in visited:
                
                visited.add(node)

                for val in links[node]:
                    dfs(val)

        dfs(0)


        return len(visited)==n

            