def numbers(n):
    count = n
    empty = n

    while empty >= 3:
        new = empty // 3
        count += new
        empty = empty % 3 + new
    if empty == 2:
        count += 1
    print(count)

while (1) :
    try:
        N = int(input())
        numbers(N)
    except EOFError:
        break
