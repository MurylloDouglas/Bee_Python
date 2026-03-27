a,b,c = map(int,input().split())
v1 =  b -a
v2 =  c -b

if v1<0:
    if v2>=0 or v2>v1:
        print(':)')
    else:
        print(':(')
elif v1>0:
    if v2<=0 or v1>v2:
        print(':(')
    else:
        print(':)')
else:   
    if v2>v1:
        print(':)')
    else:
        print(':(')