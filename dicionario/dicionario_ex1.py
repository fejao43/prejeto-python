brasil = []
estado = {}

for i in range(3):
    estado['UF'] = str(input('Digite o nome do estado: '))
    estado['SIGLA'] = str(input('Digite a sigla: '))
    brasil.append(estado.copy())

for g in brasil:
    for r in g.values():
        print(r, end = ' ')
        print()