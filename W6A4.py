# W6A4
pairs = input().split()
result_dict = {}
for pair in pairs:
    key, value = pair.split(':')
    if key in result_dict:
        result_dict[key].append(value)
    else:
        result_dict[key] = [value]
print(result_dict)