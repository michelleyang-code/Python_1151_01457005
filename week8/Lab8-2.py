A = list(map(int, input().split()))

def quick_sort(A):
    if len(A) <= 1:
        return A
    pivot = A[-1]
    rest = A[:-1]
    smaller = [x for x in rest if x <= pivot]
    larger = [x for x in rest if x > pivot]
    return quick_sort(smaller) + [pivot] + quick_sort(larger)

ans = quick_sort(A)
for i in ans:
    print(i,end = " ")