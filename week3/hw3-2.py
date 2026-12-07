N, Dsq = map(int, input().split())
list =[]
set = set()

for _ in range(N):
    node = tuple(map(int, input().split()))
    list.append(node)

for i in range(N):
    for j in range(i+1, N):
       s1 = list[i]
       s2 = list[j]
       if (s1[3] != s2[3]):
           dsq = (s1[0] - s2[0])**2 + (s1[1] - s2[1])**2 + (s1[2] - s2[2])**2
           if(dsq <= Dsq):
               pair = tuple(sorted([s1, s2]))
               set.add(pair)

print(f"Interference Pairs: {len(set)}")
for pair in sorted(set):
    print(f"{pair[0]} <-> {pair[1]}")
