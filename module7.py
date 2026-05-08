#Given a sentence, split into words, then join using " | " as separator and print
s = input("Enter sentence: ")
words = s.split()

result = ""
i = 0
while i < len(words):
    result += words[i]   
    if i < len(words) - 1:
        result += " | "         
    i += 1
print(result)