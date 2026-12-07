n = int(input())
if n <= 1:
    print("Invalid input")
else:
    out_space = n - 1
    in_space = -1 
    for i in range(1, 2 * n):#i=1;i<2*n
        if in_space < 0:
            print(" " * out_space + "*")
        else:
            print(" " * out_space + "*" + " " * in_space + "*")
        if i < n:#i<n上半部
            out_space -= 1
            in_space += 2
        else:
            out_space += 1
            in_space -= 2