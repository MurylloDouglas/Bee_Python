t = int(input())
regras = {
    'tesoura':['papel','lagarto'],
    'papel':['pedra','Spock'],
    'pedra':['lagarto','tesoura'],
    'lagarto':['papel','Spock'],
    'Spock':['pedra','tesoura']
}
for i in range(1,t+1):
    shel,raj = input().split()
    if shel == raj:
        print(f'Caso #{i}: De novo!')
    elif raj in regras[shel]:
        print(f'Caso #{i}: Bazinga!')
    else:
        print(f'Caso #{i}: Raj trapaceou!')


