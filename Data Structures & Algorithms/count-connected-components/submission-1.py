class Solution:
    def countComponents(self, n: int, edges: List[List[int]]) -> int:
        

        #everytime the length of visited increases each loop, thats how you know a new connected component was introduced 

        #so lastLength starts at 0, start the loop, dfs, whatever, and then if len increases, then +1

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

        
        lastLength = 0
        counter = 0
        for i in range(n):
            dfs(i)
            if len(visited)>lastLength:
                counter += 1
                lastLength = len(visited)
        
        return counter