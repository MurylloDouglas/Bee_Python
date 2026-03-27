sum = 0
tipo = input()
for i in range(12):
    for j in range(12):
        value = float(input())
        if j>i:
            sum+= value
if tipo == 'S':
    print(sum)
else:
    print(f'{sum/66:.1f}')