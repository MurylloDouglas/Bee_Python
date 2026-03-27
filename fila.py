while True:
    n = int(input())
    fila = list(map(int,input().split()[:n]))
    fila.sort()
    espera=0
    tot=0
    for i in fila:
        if espera<=i:
            espera+=i
            tot+=1
    print(tot)