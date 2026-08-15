numeros = []

while True:
    numeros.append(int(input('digite um numero: [0 = sair] ')))
    if numeros[-1] == 0:
        break
print('numeros pares: ', end = '')
for i in numeros:
    if numeros[i] % 2 == 0:
        print(' ',numeros[i], end= ' ')
print('numeros impas: ', end = '')
for j in numeros:
    if numeros[j] % 2 != 0:
        print(f' {numeros[j]} ', end='')
