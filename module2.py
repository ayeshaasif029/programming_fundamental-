#Given nums=[9,2,11,7,11,3], find the second largest distinct value using loops
nums = [9, 2, 11, 7, 11, 3]
distinct = list(set(nums))       
distinct.sort(reverse=True)         
print("Second largest distinct =", distinct[1])
