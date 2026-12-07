N = int(input())
students = {}
for _ in range(N):
    s = input().split(" ", 1)
    students[s[0]] = s[1]

Q = int(input())
for _ in range(Q):
    num = input()
    if num in students:
        print(students[num])
    else:
        print("Not found")


def main():
    N = int(input().strip())
    students = {}
    for _ in range(N):
        # 讀取並去除首尾空白，再進行切割
        s = input().strip().split(" ", 1)
        students[s[0]] = s[1]

    Q = int(input().strip())
    for _ in range(Q):
        # 根據 Hint：搜尋字串記得去空格
        num = input().strip()
        if num in students:
            print(students[num])
        else:
            print("Not found")

# 呼叫函式執行
main()
