import re 

text = input()
sentences = re.split (r'(?<=[.?!]) *', text)
sentences.pop()

print(f"{20*'-'}")
for str in sentences:
    print (str)
print(f"{20*'-'}")
print (f'Предложение в тексте: {len(sentences)}')