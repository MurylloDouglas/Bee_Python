lista = [0]*61
lista[0] = 0    
lista[1] = 1

for i in range(2,61):
    lista[i]= lista[i-1] + lista[i-2]

t = int(input())
for c in range(t):
    n = int(input())
    print(f'Fib({n}) = {lista[n]}')