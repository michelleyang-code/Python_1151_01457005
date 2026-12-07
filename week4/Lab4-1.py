def carry_count(a, b):
    count = 0
    carry = 0
    while(a > 0 or b > 0):
        sum = (a % 10) + (b % 10) + carry
        if(sum >= 10):
            count += 1
            carry = 1
        else:
            carry = 0
        a //= 10
        b //= 10
    return count

while(1):
    a, b = input().split()
    a = int(a)
    b = int(b)
    if(a == 0 and b == 0):
        break
    carries = carry_count(a, b)
    if (carries == 0):
        print("No carry operation.")
    elif (carries == 1):    
        print("1 carry operation.")
    else:
        print(f"{carries} carry operations.")