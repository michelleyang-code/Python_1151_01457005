import sys


def compute_lps(pattern):
    m = len(pattern)
    lps = [0] * m
    length = 0
    i = 1

    while i < m:
        if pattern[i] == pattern[length]:
            length += 1
            lps[i] = length
            i += 1
        else:
            if length != 0:
                length = lps[length - 1]
            else:
                lps[i] = 0
                i += 1

    return lps


def kmp_search(text, pattern):
    n = len(text)
    m = len(pattern)

    if m == 0 or m > n:
        return []

    lps = compute_lps(pattern)
    matches = []

    i = 0
    j = 0

    while i < n:
        if text[i] == pattern[j]:
            i += 1
            j += 1

        if j == m:
            matches.append(i - j)
            j = lps[j - 1]
        elif i < n and text[i] != pattern[j]:
            if j != 0:
                j = lps[j - 1]
            else:
                i += 1

    return matches


def main():
    data = sys.stdin.read().splitlines()
    if len(data) < 2:
        print()
        return

    text = data[0]
    pattern = data[1]

    result = kmp_search(text, pattern)
    print(" ".join(str(x) for x in result))


if __name__ == "__main__":
    main()