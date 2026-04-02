
from collections import deque, defaultdict

def sequenceReconstruction(nums, sequences):
    n = len(nums)
    indegree = [0] * (n+1)
    adj_lst = defaultdict(list)
    
    for u,v in sequences:
        adj_lst[u].append(v)
        indegree[v] += 1

    queue = deque()
    for i in range(1, n+1):
        if indegree[i] == 0:
            queue.append(i)
    count = 0
    while queue:
        if len(queue) > 1:
            return False
        cur = queue.popleft()
        count += 1
        for neigh in adj_lst[cur]:
            indegree[neigh] -= 1
            if indegree[neigh] == 0:
                queue.append(neigh)
    return count == n  # ← if cycle exists, count < n → False

