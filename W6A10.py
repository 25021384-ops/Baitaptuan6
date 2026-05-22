
# W6A10
lst = list(map(int, input().split()))
k = int(input())
pairs = set()
for i in range(len(lst)):
    for j in range(i + 1, len(lst)):
        if lst[i] + lst[j] == k:
            pairs.add((lst[i], lst[j]))
            
result = sorted(list(pairs))
print(result)