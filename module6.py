#Input a line of text. Split into words. Print the longest word and its length
line = input("Enter a line: ")
words = line.split()

sorted_words = sorted(words, key=len, reverse=True) 
longest = sorted_words[0]                 
print("Longest:", longest)
print("Length:", len(longest))
