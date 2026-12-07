import sys
input = sys.stdin.readline
n = int(input())

while True:
    target = list(map(int, input().split()))
    if target[0] == 0:
        break
    C = []
    next_train = 1
    possible = True
    for train in target:
        if C and C[-1] == train:
            C.pop()
        else:
            while next_train <= n and next_train != train:
                C.append(next_train)#把A的車給C
                next_train += 1
            if next_train == train:#A的車跟目標相同
                next_train += 1
            else:
                possible = False
    if possible:
        print("YES")
    else:
        print("NO")