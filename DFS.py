graph = {}

n = int(input("Enter number of nodes: "))

for i in range(n):
    node = input("Enter node: ")
    graph[node] = []

e = int(input("Enter number of edges: "))

for i in range(e):
    a, b = input("Enter edge (A B): ").split()
    graph[a].append(b)
    graph[b].append(a)

visited = set()


def dfs(node):
    if node not in visited:
        print(node, end=" ")
        visited.add(node)

        for neighbour in graph[node]:
            dfs(neighbour)


start = input("Enter starting node: ")
dfs(start)
