def mdc(a,b):
    while b!=0:
        a, b = b, a % b
    return a

n = int(input())
for i in range(n):
    f1,f2 = map(int,input().split())

    result = mdc(f1,f2)
    print(result)