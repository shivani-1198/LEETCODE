
# will be using khan's algo to solve this
from collections import deque, defaultdict
def canFinish(numCourses, prerequisites):
    indegree = [0] * numCourses
    adj_lst = defaultdict(list)
    
    for u,v in prerequisites:
        adj_lst[v].append(u)
        indegree[u] += 1
    
    queue = deque()
    result = []
    for i in range(numCourses):
        if indegree[i] == 0:
            queue.append(i)
    
    while queue:
        cur = queue.popleft()
        result.append(cur)
        for neigh in adj_lst[cur]:
            indegree[neigh] -= 1
            if indegree[neigh] == 0:
                queue.append(neigh)

    if len(result) != numCourses:
        return False
    return True


