class Graph:
    def __init__(self, n):
        self.n = n
        self.adj = [[] for i in range(n)]

    # Add edge
    def addEdge(self, u, v):
        self.adj[u].append(v)
        self.adj[v].append(u)

    # DFS function to detect cycle
    def detectCycleDFS(self, node, visited, parent):
        visited[node] = True

        for neighbor in self.adj[node]:
            if not visited[neighbor]:
                if self.detectCycleDFS(neighbor, visited, node):
                    return True
            elif neighbor != parent:
                return True

        return False
class Graph:
    def __init__(self, n):
        self.n = n
        self.adj = [[] for _ in range(n)]

    def addEdge(self, u, v):
        self.adj[u].append(v)
        self.adj[v].append(u)  # Undirected graph

    # DFS helper function
    def detectCycleDFS(self, node, visited, parent):
        visited[node] = True

        for neighbor in self.adj[node]:

            # If neighbor not visited
            if not visited[neighbor]:

                if self.detectCycleDFS(neighbor, visited, node):
                    return True

            # If visited and not parent → cycle
            elif neighbor != parent:
                return True

        return False

    # Main cycle detection function
    def hasCycle(self):
        visited = [False] * self.n

        for i in range(self.n):

            if not visited[i]:

                if self.detectCycleDFS(i, visited, -1):
                    return True

        return False


# Driver Code
g = Graph(5)

g.addEdge(0, 1)
g.addEdge(1, 2)
g.addEdge(2, 3)
g.addEdge(3, 0)

if g.hasCycle():
    print("Cycle Exists")
else:
    print("No Cycle")