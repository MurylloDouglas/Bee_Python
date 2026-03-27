t = input()
sum = 0
for i in range(12):
    for j in range(12):
        v= float(input())
        if i>j and i+j<11:
            sum+=v
if t == 'S':
    print(sum)
else:
    print(f'{sum/30:.1f}')