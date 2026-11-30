text = input()

while '(' in text or ')' in text:
    pos1 = text.rfind('(')
    pos2 = text.find(')', pos1)
    text = text.replace(text[pos1:pos2+1], "")
    text = text.replace(" .", ".")
    text = text.replace(" ,", ",")

print (text)