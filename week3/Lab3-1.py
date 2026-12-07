n, m = input().split()
n = int(n)
m = int(m)

n_set = set(map(int,input().split()))
m_set = set(map(int,input().split()))

friends = n_set & m_set

print(len(friends))
friends = sorted(friends)
for i in friends:
    print(i, end=" ")