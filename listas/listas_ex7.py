perg = str(input('quer cadastrar usuarios: [S/N] '))
usuarios = []
i = 0
maior = float
menor = float
while perg == 's':
    cadastro = []
    cadastro.append(float(input('digite o peso: ')))
    cadastro.append(str(input('digite o nome: ')))
    cadastro.append(int(input('digite a idade: ')))
    usuarios.append(cadastro)
    i += 1
    perg = str(input('quer continuar cadastrando usuarios: [S/N] '))
orga = sorted(usuarios)
print(f' O menor peso foi do {orga[0][1]} com {orga[0][0]} \n O maior peso foi do {orga[-1][-2]} com o peso {orga[-1][-0]} \n pessoas cadastradas: {i}')


