text = input()
text = text.upper()
words = text.split()
result = ""
for word in words:
    if len(word) >= 3:
        result += word[0]
print (result)