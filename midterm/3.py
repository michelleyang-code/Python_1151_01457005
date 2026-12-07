import sys
from collections import defaultdict


def main():
    data = sys.stdin.read().split()
    if not data:
        return

    n = int(data[0])
    sequences = data[1 : 1 + n]

    groups = defaultdict(list)
    for seq in sequences:
        key = "".join(sorted(seq))
        groups[key].append(seq)

    clustered = []
    for group in groups.values():
        group.sort()
        clustered.append(group)

    clustered.sort(key=lambda g: (-len(g), g[0]))

    for group in clustered:
        print(" ".join(group))


if __name__ == "__main__":
    main()