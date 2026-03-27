def crivo_primos(n):
    p = [True] * n
    p[0] = p[1] = False
    for i in range(2, int(n**0.5) + 1):
        if p[i]:
            for j in range(i*i, n, i):
                p[j] = False
    return p

N = 1000001
eh_primo = crivo_primos(N)

# Contar fatores primos com repetição - OTIMIZADO
O = [0] * N
for i in range(2, N):
    if eh_primo[i]:
        j = i
        while j < N:
            k = j
            while k < N:
                O[k] += 1
                k += j
            j *= i

# p(n)
p = [1 if O[i] >= 2 and eh_primo[O[i]] else -1 for i in range(N)]
p[0] = -1

# Prefix
pref = [0] * N
for i in range(1, N):
    pref[i] = pref[i-1] + p[i]

import sys
input = sys.stdin.read().split()
idx = 0
caso = 1

while idx < len(input):
    L = int(input[idx])
    U = int(input[idx+1])
    idx += 2
    
    if L == -1:
        break
    
    ans = float('-inf')
    mn = pref[L-1]
    
    for b in range(L, U+1):
        ans = max(ans, pref[b] - mn)
        mn = min(mn, pref[b])
    
    print(f'{caso}. {ans}')
    caso += 1