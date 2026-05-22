# W6A8
strings = input().split()
counts = {}
for s in strings:
    counts[s] = counts.get(s, 0) + 1
print(counts)


