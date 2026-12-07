i = 1
j = 1
count = 1
n = int(input())
if n <= 0:
    print("Invalid input")
else:   
    for i in range(n):
        for j in range(i+1):
            print(f"{count}", end=" ")
            count += 1
        print()
        j = 1