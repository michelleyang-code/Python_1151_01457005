import sys

def solve():
    n = int(input().strip())

    matrix= [[0] * n for _ in range(n)]

    if n % 2 == 1:
        r,c = n // 2,n // 2
    else:
        r,c = n // 2,n // 2 -1

    dirs = [(0,1),(-1,0),(0,-1),(1,0)]
    num = 1
    matrix[r][c] = num
    step = 1
    dir_idx = 0

    while num < n*n:
        for _ in range(2):
            dr,dc = dirs[dir_idx]
            for _ in range(step):
                if num >= n*n:
                    break
                r += dr
                c += dc
                num += 1
                matrix[r][c] = num
            dir_idx = (dir_idx + 1)%4
        step += 1

    w = len(str(n*n))
    for row in matrix:
        print(" ".join(f"{val:>{w}}"for val in row))

solve()
