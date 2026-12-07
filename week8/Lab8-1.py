N, K = map(int, input().split())
A = list(map(int, input().split()))

left = 0
sum = 0
max_len = 0

for right in range(N):
    sum += A[right]
    while sum > K:
        sum -= A[left]
        left += 1
    len = right - left +1
    if len > max_len:
        max_len = len

print(max_len)
