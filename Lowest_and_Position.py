n = int(input())

valores = list(map(int,input().split()))
menor = valores[0]
pos = 0

for c in range(n):
    if valores[c]<menor:
        menor=valores[c]
        pos = c
print(f'Menor valor: {menor}')
print(f'Posição: {pos}')