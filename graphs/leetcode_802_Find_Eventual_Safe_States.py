from collections import deque
def eventualSafeNodes(graph):
    # graph[i] = list of neighbors of i
    # reversing means: for every edge i → j, create j → i
    n = len(graph)
    rev = [[] for _ in range(n)]
    indegree = [0] * n
    for i in range(n):
        for j in graph[i]:      # i → j exists
            rev[j].append(i)    # add j → i in reversed graph
    for i in range(0,len(rev)):
        for j in rev[i]:
            indegree[j] += 1

    queue = deque()

    # adding terminal nodes to the queue in the begining
    for i in range(n):
        if indegree[i] == 0:
            queue.append(i)
    
    result = []
    while queue:
        cur = queue.popleft()
        result.append(cur)

        for neigh in rev[cur]:
            indegree[neigh] -= 1
            if indegree[neigh] == 0:
                queue.append(neigh)
    result.sort()
    print(result)
