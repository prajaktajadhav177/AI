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

start = input("Enter starting node: ")

visited = []
queue = [start]

while queue:
    node = queue.pop(0)

    if node not in visited:
        print(node, end=" ")
        visited.append(node)
        queue.extend(graph[node])
