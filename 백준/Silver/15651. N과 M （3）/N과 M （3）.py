N, M = map(int, input().split())

seq = []
visited = [False] * (N+1)
def dfs():
    if len(seq) == M:
        print(*seq)
        return

    for i in range(1, N+1):
        if visited[i]:
            continue

        # visited[i] = True
        seq.append(i)

        dfs()
        seq.pop()
        # visited[i] = False

    
dfs()