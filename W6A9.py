# W6A9
dict1 = eval(input())
dict2 = eval(input())
merged = dict1.copy()
for k, v in dict2.items():
    merged[k] = merged.get(k, 0) + v
sorted_merged = dict(sorted(merged.items()))
print(sorted_merged)

