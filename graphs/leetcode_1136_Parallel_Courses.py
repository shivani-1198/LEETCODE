

from collections import deque, defaultdict

def minimumSemesters(n, relations):
    indegree = [0] * (n+1)
    adj_list = defaultdict(list)
    for u, v in relations:
        adj_list[u].append(v)
        indegree[v] += 1
    
    queue = deque()
    num_sem = 0
    for i in range(1, n+1):
        if indegree[i] == 0:
            queue.append(i)
    courses_taken = 0


    while queue:
        for _ in range(len(queue)):  # entire current level = one semester
            cur = queue.popleft()
            courses_taken += 1
            for neigh in adj_list[cur]:
                indegree[neigh] -= 1
                if indegree[neigh] == 0:
                    queue.append(neigh)
        num_sem += 1  # after processing full level

    if courses_taken != n:
        return -1
    return num_sem

