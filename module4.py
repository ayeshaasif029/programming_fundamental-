#Given a=[1,2,3,4,5], insert value 99 at index k (input k). Do not use insert()
a = [1, 2, 3, 4, 5]
k = int(input("Enter index k (0..5): "))
value = 99

a = a[:k] + [value] + a[k:]
print(a)
