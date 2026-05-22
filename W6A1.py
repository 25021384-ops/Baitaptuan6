# W6A1
lst = list(map(int, input().split()))
seen = set()
result = []
for num in lst:
    if num not in seen:
        result.append(num)
        seen.add(num)
print(result)


