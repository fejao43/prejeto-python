#numero maior e em qual posição ele ta

lista = []

for i in range(5):
    valor = int(input('digite o valor: '))
    lista.append(valor)

numMaior = max(lista)
numMneor = min(lista)

for k in range(5):
    if numMaior == lista[k]:
        print(f'o numero maior é {numMaior} que esta na posição {k}')
        


for j in range(5):
    if numMneor == lista[j]:
        print(f'o numero menor é {numMneor} que esta na posição {j}')
    








