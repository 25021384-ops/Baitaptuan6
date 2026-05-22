# W6A2
lst = list(map(int, input().split()))
result = []
current_sum = 0
for num in lst:
    current_sum += num
    result.append(current_sum)
print(result)