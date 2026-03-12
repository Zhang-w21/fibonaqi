# 递归
def fb(n) :
    if n == 1 or n == 2 :
        return 1
    else :
        return fb( n - 1 ) + fb( n - 2 )
n = 6
print(fb(n))
# 非递归
list = [1,1]
n = 6
for i in range(2,n):
    list.append(list[i-1]+list[i-2])
print(list)