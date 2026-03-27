def algoritm(n,k):
    surv=0
    for i in range(1,n+1):
        surv = (surv+k)%i
    return surv+1

NC = int(input())

for c in range(1,NC+1):
    n, k = map(int,input().split())
    
    survivor = algoritm(n,k)
    print(f'Case {c}: {survivor}')