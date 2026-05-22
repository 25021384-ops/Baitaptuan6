# W6A12
lst = list(map(int, input().split()))
counts = {}
for num in lst:
    counts[num] = counts.get(num, 0) + 1
    
max_count = max(counts.values())
most_frequent = [num for num, count in counts.items() if count == max_count]
print(min(most_frequent))


