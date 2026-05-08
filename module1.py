#Given a=[1,2,4,2,5,2,6], remove all 2s and print the final list
a = [1, 2, 4, 2, 5, 2, 6]
for x in a[:]:       
    if x == 2:
        a.remove(x)
print(a)
