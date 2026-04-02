
from collections import defaultdict, deque

def alienOrder(words):
    # phase 1: collect all nodes
    nodes = set()
    for word in words:
        for c in word:
                nodes.add(c)

    # phase2: build graphs
    graph = defaultdict(list)
    for i in range(len(words) -1):
         w1 = words[i]
         w2 = words[i+1]
         for c1, c2 in zip(w1,w2):
              if c1 != c2:
                graph[c1].append(c2)
                break
              else:
                   if len(w1) > len(w2):
                        return ""
                   
    # phase 3: kahn's topo sort
    in_degree = {node: 0 for node in nodes}
    for node in nodes:
        for neighbor in graph[node]:
            in_degree[neighbor] += 1
    queue = deque()
    for n in in_degree:
        if(in_degree[n] == 0):
             queue.append(n)
    
    result = []
    while queue:
         cur = queue.popleft()
         result.append(cur)

         for neigh in graph[cur]:
              in_degree[neigh] -= 1
              if in_degree[neigh] == 0:
                   queue.append(neigh)

    if len(result) != len(nodes):
         return ""
    return "".join(result)

            
