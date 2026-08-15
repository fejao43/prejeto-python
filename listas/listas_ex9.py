matriz = []
k = 0
for i in range(9):
    coluna = []
    coluna.append(int(input('digite um valor: ')))
    matriz.append(coluna)

for i in range(3):
    for j in range(3):
        print(f'{matriz[k]}', end='')
        k += 1
    print()

    