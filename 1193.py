n = int(input())

for i in range(1,n+1):
    v,t = input().split()
    if t  == 'dec':
        n = int(v)
    elif t == 'hex':
        n = int(v,16)
    else:
        n = int(v,2)
    print(f'Case {i}:')
    if t  == 'dec':
            print(f'{n:x} hex')
            print(f'{n:b} bin')
    elif t == 'hex':
            print(f'{n:d} dec')    
            print(f'{n:b} bin')   
    else:
            print(f'{n:d} dec') 
            print(f'{n:x} hex') 
    print()