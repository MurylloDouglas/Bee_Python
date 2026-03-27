import sys

def soluction():
    limit = 1000001

    tfatores = [0] * limit
    spf = [0]*limit
    tempPrimos = [False]*limit
    primos =[]

    for i in range(2, limit):
        if spf[i] == 0:
            spf[i] = i
            tfatores[i] = 1
            primos.append(i)
            tempPrimos[i] = True
        for p in primos:
            x = i*p
            if x>= limit:
                break
            spf[x] = p
            tfatores[x] = tfatores[i]+1
            if i%p == 0:
                break

    tpontos = [0] * limit
    tpontos[1] = -1
    
    for c in range(2, limit):
        if tempPrimos[c]:
            tpontos[c] = -2
        else:
            tpontos[c] = tfatores[c] -1

    caso = 1
    entrada = sys.stdin
    while True:
        
        l,u = map(int,entrada.readline().split())
        if l == -1 and u == -1:
            break

        maximum = -10**18
        highest = 0
        
        for h in range(l, u + 1):
            update = tpontos[h]
            if highest+update<update:
                highest = update
            else:
                highest+=update
            if highest>maximum:
                maximum = highest

        sys.stdout.write(f'{caso}. {int(maximum)}\n')
        sys.stdout.flush()
        caso += 1

if __name__ == "__main__":
    soluction()