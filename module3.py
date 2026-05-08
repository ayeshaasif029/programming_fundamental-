#Given a=[10,20,30,40,50], rotate left by 1: result should be [20,30,40,50,10].
a = [10, 20, 30, 40, 50]
a = a[1:] + a[:1]      
print(a)
