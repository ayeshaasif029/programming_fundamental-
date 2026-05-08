#Given a=[3,3,2,3,1,2,4,4], create a new list of unique elements preserving order.
a = [3, 3, 2, 3, 1, 2, 4, 4]
u = []
i = 0
while i < len(a):
    if a[i] not in u:     
        u.append(a[i])
    i += 1
print(u)