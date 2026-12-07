def palindrome(s):
    is_palindrome = 1
    length = len(s)
    first = 0
    last = length - 1
    while(first <= last):
    
        if(s[first] == s[last]):
            first += 1
            last -= 1
            is_palindrome = 1
        else:
            is_palindrome = 0
            break
    return is_palindrome

def mirrored(s):
    is_mirrored = 1
    dict = {"A":"A", "E":"3", "3":"E", "H":"H", "I":"I", "J":"L", "L":"J", "M":"M", "O":"O", "S":"2", "2":"S", "T":"T", "U":"U", "V":"V", "W":"W", "X":"X", "Y":"Y", "Z":"5", "5":"Z", "1":"1", "8":"8"}
    length = len(s)
    first = 0
    last = length - 1
    while(first <= last):
        if(dict.get(s[first]) == s[last]):
            first += 1
            last -= 1
            is_mirrored = 1
        else:
            is_mirrored = 0
            break 
    return is_mirrored        

while True:
    try:
        s = input().strip()
        palindrome_result = palindrome(s)
        mirrored_result = mirrored(s)
        if(palindrome_result == 1 and mirrored_result == 1):
            print(f"{s} -- is a mirrored palindrome.")
        elif(palindrome_result == 1 and mirrored_result == 0):
            print(f"{s} -- is a regular palindrome.")
        elif(palindrome_result == 0 and mirrored_result == 1):
            print(f"{s} -- is a mirrored string.")
        else:
            print(f"{s} -- is not a palindrome.")

        print()
    except EOFError:
        break