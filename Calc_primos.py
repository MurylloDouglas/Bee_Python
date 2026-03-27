def primo(n):
    if n<2:
        return False
    for i in range(2,int(n**0.5)+1):
        if i%n == 0:
            return False
        return True

n  = int(input())
if primo(n):
    print('Primo')
else:
    print('Nao e primo')