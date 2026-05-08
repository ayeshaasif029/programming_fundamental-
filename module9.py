#Given a=[1,1,1,2,2,3,4,4], print each distinct value with its frequency
a = [1, 1, 1, 2, 2, 3, 4, 4]

for x in sorted(set(a)):    
    print(x, "->", a.count(x))     
