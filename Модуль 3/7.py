raw=input('Enter number:')
num=int(raw) if raw.lstrip('-').isdigit() else sum(ord(c) for c in raw)
print(num)
