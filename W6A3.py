# W6A3
tup = tuple(map(int, input().split()))
k = int(input())
if len(tup) > 0:
    k = k % len(tup)
    tup = tup[k:] + tup[:k]
print(tup)


