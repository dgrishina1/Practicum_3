import math
a=int(input())
b=int(input())
c=int(input())
aa=math.degrees(math.acos((b**2+c**2-a**2)/(2*b*c)))
ab=math.degrees(math.acos((a**2+c**2-b**2)/(2*a*c)))
ac=180-aa-ab
print(aa)
print(ab)
print(ac)
