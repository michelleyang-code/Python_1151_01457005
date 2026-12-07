def solve():
    n = int(input())
    grid = []
    for i in range(n):
        row = list(map(int, input().split()))
        grid.append(row)

    # 檢查起點和終點是否為牆壁
    if grid[0][0] == 1 or grid[n-1][n-1] == 1:
        print(0)
        return

    # 上、下、左、右
    dirs = [(-1, 0), (1, 0), (0, -1), (0, 1)]

    def dfs(r, c):

        # 抵達終點
        if r == n-1 and c == n-1:
            return 1

        # 標記目前位置已走過
        grid[r][c] = 1

        paths = 0

        # 嘗試四個方向
        for dr, dc in dirs:
            nr = r + dr
            nc = c + dc

            # 檢查是否在範圍內，而且可以通行
            if 0 <= nr < n and 0 <= nc < n and grid[nr][nc] == 0:
                paths += dfs(nr, nc)

        # 回溯：恢復原本的狀態
        grid[r][c] = 0

        return paths

    print(dfs(0, 0))

solve()

