t = input()
sum = 0
for i in range(12):
    for j in range(12):
        v = float(input())

        if i+j>11 and i>j:
            sum+=v
if t == 'S':
    print(sum)
else:
    print(f'{sum/30:.1f}')