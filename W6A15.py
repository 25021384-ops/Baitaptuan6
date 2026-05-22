# W6A15
d = eval(input())
k = int(input())
filtered_d = {key: value for key, value in d.items() if value > k}
print(filtered_d)