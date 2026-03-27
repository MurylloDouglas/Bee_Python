# x,y = map(int,input().split())
# for i in range(1,y+1):
#     if i %x == 0:
#         print(i)
#     else:
#         print(i, end=' ')
    
while True:
    x = int(input())

    if x == 0:
        break
    for i in range(1,x+1):
        if i <x:
            print(i,end=' ')
        else:
            print(i)
    