matriz = [[0,0,0],
          [0,0,0],
          [0,0,0]]

for i in range(3):
    for j in range(3):
        matriz[i][j] = int(input('digite um valor: '))
    
for i in range(3):
    for j in range(3):
        print(matriz[i][j], end='')
    print()
s = 0
for i in range(3):
    for j in range(3):
        if matriz[i][j]%2 == 0:
            s += matriz[i][j]      


print(f' a soma da ultima coluna: {matriz[0][2] + matriz[1][2] + matriz[2][2]}')
print(f'soma das colunas pares: {s}')
print(f'o maior numero da segunda linha {max(matriz[1])}')
