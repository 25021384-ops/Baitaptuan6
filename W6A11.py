# W6A11
tup = eval(input())
evens = tuple(x for x in tup if x % 2 == 0)
odds = tuple(x for x in tup if x % 2 != 0)
print(evens)
print(odds)


