t = int(input())

for c in range(t):
    v = int(input())
    sum=0
    for i in range(1,v):
        if v%i == 0:
            sum+= i
    if sum == v:
        print(f'{v} eh perfeito')
    else:
        print(f'{v} nao eh perfeito')