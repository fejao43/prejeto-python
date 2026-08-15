lista = []
valor = int
valor = int(input('digite um valor: '))
lista.append(valor)
while True:
    perg = str(input('quer continuar? [S/N]'))
    if perg in 'sS':
        valor = int(input('digite outro valor: '))
        if (valor in lista) == True:
            print('valor ja atribuido a lista')
        else:
            lista.append(valor)
    elif perg in 'Nn':
        break

print(sorted(lista))

