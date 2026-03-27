t=0
g=0
i=0
emp=0
while True:
    ig,gg = map(int,input().split())
    t+=1

    if ig >gg:
        i+=1
    elif gg>ig:
        g+=1
    else:
        emp+=1

    print('Novo grenal (1-sim 2-nao)')
    r = int(input())
    if r == 2:
        break

print(f'{t} grenais')
print(f'Inter:{i}')
print(f'Gremio:{g}')
print(f'Empates:{emp}')

if i >g:
    print('Inter venceu mais')
elif g>i:
    print('Gremio venceu mais')
else:
    print('Não houve vencedor')