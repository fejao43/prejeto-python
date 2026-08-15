numeros = []
numeros_pares = []
numeros_impas = []
while True:
    numeros.append(int(input('digite um valor: ')))
    perg = str(input('quer continuar? [S/N]'))
    if perg in 'Nn':
        break
for i in range(len(numeros)):
    if (numeros[i] % 2) == 0:
        numeros_pares.append(numeros[i])
    elif (numeros[i] % 2) == 1:
        numeros_impas.append(numeros[i])

print(f'numeros pares: {numeros_pares}\nnumeros impas: {numeros_impas}')