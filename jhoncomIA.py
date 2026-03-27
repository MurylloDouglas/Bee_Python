import sys

N = 1_000_001

# ===== Crivo + SPF =====
eh_primo = [True] * N
eh_primo[0] = eh_primo[1] = False
spf = list(range(N))

for i in range(2, int(N ** 0.5) + 1):
    if eh_primo[i]:
        for j in range(i * i, N, i):
            if eh_primo[j]:
                eh_primo[j] = False
                spf[j] = i

# ===== Contar fatores primos com repetição =====
O = [0] * N
for i in range(2, N):
    O[i] = O[i // spf[i]] + 1

# ===== p(n) =====
p = [-1] * N
for i in range(2, N):
    if O[i] >= 2 and eh_primo[O[i]]:
        p[i] = 1

# ===== Prefix sum =====
pref = [0] * N
for i in range(1, N):
    pref[i] = pref[i - 1] + p[i]

# ===== Entrada e consultas =====
data = sys.stdin.read().split()
idx = 0
caso = 1

while True:
    L = int(data[idx])
    U = int(data[idx + 1])
    idx += 2

    if L == -1:
        break

    # Kadane no intervalo [L, U]
    mn = pref[L - 1]
    ans = -10**18

    for b in range(L, U + 1):
        ans = max(ans, pref[b] - mn)
        mn = min(mn, pref[b])

    print(f"{caso}. {ans}")
    caso += 1