N=int(input())
C=int(input())
K=int(input())
page=(K-1)//(N*C)+1
column=((K-1)//N)%C+1
row=(K-1)%N+1
print("страница", page,"столбец", column,"строка", row)
