line = int(input())
op = input()
sum,value =0,0
for c in range(0,12):
    for j in range(0,12):
        value = float(input())
        if c == line:
            sum+=value
if op == 'S':
    print(f'{sum:.1f}')
else:
    print(f'{sum/12:.1f}')