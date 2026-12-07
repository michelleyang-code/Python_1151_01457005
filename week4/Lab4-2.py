text = input().split()
count = {}
for i in text:
    s = i.lower()
    if s in count:
        count[s] += 1
    else:
        count[s] = 1

for key in count:
    print(f"{key} {count[key]}")
