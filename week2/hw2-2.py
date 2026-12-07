import sys

arr = []

for line in sys.stdin:
    for t in line.split():
        arr.append(int(t))
        
        j = len(arr) - 1
        while j > 0 and arr[j] < arr[j-1]:
            arr[j], arr[j-1] = arr[j-1], arr[j]
            j -= 1
            
        n = len(arr)
        if n % 2 != 0:
            print(arr[n // 2])
        else:
            print((arr[n // 2 - 1] + arr[n // 2]) // 2)