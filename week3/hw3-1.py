n = int(input())

for _ in range(n):
    s = input()
    count = {}
    for char in s:
        if char in count:
            count[char] += 1
        else:
            count[char] = 1
    max_char = ""
    max_count = 0
    for key, value in count.items():
        if value > max_count:
            max_count = value
            max_char = key
    #ans = max(count, key=count.get)
    print(max_char)