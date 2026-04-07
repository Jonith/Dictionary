text_dict = {'a' :2,'b':2,'c':2,'d':2,'e': 4, 'f': 6}
print(text_dict)
K=2
C=0
for key in text_dict:
    if text_dict[key] == K:
        C+=1
print("count is =",C)
