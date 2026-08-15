numeros = []

for i in range(5):
    valor = int(input('digite um numero: '))
    if (valor in numeros) == True:
        print('numero ja adicionado a lista')
    elif i == 0 or valor > numeros[-1]:
        numeros.append(valor)
        print('adicionado ao final da lista')
    else:
        posi = 0
        while posi < len(numeros):
            if valor <= numeros[posi]:
                numeros.insert(posi,valor)
                print(f'adicionado a posição {posi}')
                break
            posi += 1
            
print(numeros)       
        

    


    
