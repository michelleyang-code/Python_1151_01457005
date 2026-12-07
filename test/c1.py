import sys

def solve():
    T = sys.stdin.readline().rstrip('\n')
    C = sys.stdin.readline().rstrip('\n')

    if len(C) * 0.3 > 0.4:
        count = T.count(C)
        remain = len(T) - count * len(C)
        total = count * 0.4 + remain * 0.3
    else:
        total = len(T) * 0.3

    print(f"{total:.1f}")

if __name__ == "__main__":
    solve()
