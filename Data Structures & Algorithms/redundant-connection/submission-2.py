class Solution:
    def findRedundantConnection(self, edges: List[List[int]]) -> List[int]:

        #add links to the adjacency list one by one to build out the graph
        #run dfs every single edge to check whether the two points are connected yet
        #don't fully build out the graph because they will always be connected once the graph is built out 
        #for each key, it has a parent -> check whether key is in visited, if it is, return false (connected)

        links = defaultdict(list)

        def dfs(key):
            
            visited.add(key)

            for neighbor in links[key]:

                if neighbor not in visited:

                    dfs(neighbor)

        for edge in edges:

            a = edge[0]
            b = edge[1]

            visited = set()

            dfs(a)

            if a in visited and b in visited:
                return [a, b]

            links[a].append(b)
            links[b].append(a)

            

            