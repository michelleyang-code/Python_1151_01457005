def BubbleSort(s, n):
    for i in range(n-1):
        for j in range(0, n-i-1):
            if s[j] > s[j+1]:
                s[j], s[j+1] = s[j+1], s[j]

n = int(input())

list1 = [] 
list2 = [] 

strlist = input().split()#將讀進來的一整行 切字存進串列

for i in range(n):
    num = int(strlist[i])#轉數字
    list1.append(num)#把數字存進串列
    list2.append(num)

BubbleSort(list2, n)

for i in range(n):
    print(f"{list1[i]}", end=" ")
print() 

for i in range(n):
    print(f"{list2[i]}", end=" ")
print()