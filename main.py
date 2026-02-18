# 1
n = int(input())
mx = -10**9
mn = 10**9
for i in range(n):
    x = int(input())
    if x > mx:
        mx = x
    if x < mn:
        mn = x
print(mx)
print(mn)

# 2
n = int(input())
even = 0
odd = 0
for i in range(n):
    x = int(input())
    if x % 2 == 0:
        even += x
    else:
        odd += x
print(even)
print(odd)

# 3
n = int(input())
pos = neg = zer = 0
for i in range(n):
    x = int(input())
    if x > 0:
        pos += 1
    elif x < 0:
        neg += 1
    else:
        zer += 1
print(pos)
print(neg)
print(zer)

# 4
n = int(input())
largest_even = None
for i in range(n):
    x = int(input())
    if x % 2 == 0:
        if largest_even is None or x > largest_even:
            largest_even = x
print(largest_even)

# 5
n = int(input())
smallest_odd = None
for i in range(n):
    x = int(input())
    if x % 2 == 1:
        if smallest_odd is None or x < smallest_odd:
            smallest_odd = x
print(smallest_odd)
