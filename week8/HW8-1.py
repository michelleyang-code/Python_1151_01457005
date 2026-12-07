from collections import deque

def solve():
    H, W = map(int, input().split())
    grid = [list(input().strip()) for _ in range(H)]

    start = None
    target = None
    for r in range(H):
        for c in range(W):
            if grid[r][c] == 'S':
                start = (r, c)
            elif grid[r][c] == 'T':
                target = (r, c)

    queue = deque([(start[0], start[1], 0)])
    visited = [[False] * W for _ in range(H)]
    visited[start[0]][start[1]] = True

    directions = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    while queue:
        r, c, dist = queue.popleft()

        if (r, c) == target:
            print(dist)
            return

        for dr, dc in directions:
            nr, nc = r + dr, c + dc

            if 0 <= nr < H and 0 <= nc < W:
                if not visited[nr][nc] and grid[nr][nc] != '#':
                    visited[nr][nc] = True
                    queue.append((nr, nc, dist + 1))

    print(-1)

if __name__ == "__main__":
    solve()