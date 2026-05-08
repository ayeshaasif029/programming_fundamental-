#Sort a=[8,3,5,2,9,1] in ascending order using bubble sort (no sort())
a = [8, 3, 5, 2, 9, 1]
n = len(a)
passnumber = 0
while passnumber < n - 1:           
    i = 0
    while i < n - 1 - passnumber:
        if a[i] > a[i + 1]:
            a[i], a[i + 1] = a[i + 1], a[i]
        i += 1
    passnumber += 1
print(a)
