c = int(input())
t = input()
sum=0
for i in range(12):
    for j in range(12):
        value = float(input())
        if c == j:
            sum+=value
if t == 'M':
    print(f'{sum/12:.1f}')
elif t == 'S':
    print(f'{sum:.1f}') 
