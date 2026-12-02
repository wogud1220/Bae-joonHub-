
N, M = map(int, input().split())

seq = []
visited = [False] * (N+1)
def dfs(start):
    if len(seq) == M:
        print(*seq)
        return

    for i in range(start, N+1):
        if visited[i]:
            continue

        # visited[i] = True
        seq.append(i)

        dfs(i+1)
        seq.pop()
        # visited[i] = False

    
dfs(1)
