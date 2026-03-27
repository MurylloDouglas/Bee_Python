while True:
    def calc(a,b):
        v = [0]*10
        for i in range(a,b+1):
            txt = str (i)
            for value in txt:
                index = int(value)
                v[index] +=1
        return v
    
    a,b = map(int,input().split())
    if a and b == 0:
        break
    else:
        print(calc(a,b))