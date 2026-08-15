numeros = []
i = 0
perg = str(input('quer continuar? [S/N]: ')) 
while perg in 'Ss':
     numeros.append(int(input(f'digite o {i}° valor: ')))
     
     perg = str(input('quer continuar? [S/N]: '))
     i+=1
if 5 in numeros:
    print('o numero 5 apareceu na lista')
else:
    print('o numero 5 nao ta na lista')

print(f'os numeros em decrecentes:{sorted(numeros, reverse=True)}')
print(f'voce digitou {i} elementos')


