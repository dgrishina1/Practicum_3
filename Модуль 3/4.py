x,y,n=map(int,input().split())
sk=(x*100)+y
s=n*sk
a=s//100
b=s%100
print(a,'руб.',b,'коп.')
