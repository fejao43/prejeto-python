cadastro = []
#cadastro do boletim
while True:
    boletim = []
    boletim.append(str(input('digite o nome: ')))
    soma = 0
    for i in range(2):
        nota = float(input('digite a primeira nota: '))
        soma += nota
        boletim.append(nota)
    media = soma/2
    boletim.append(media) 
        
    cadastro.append(boletim)
    perg = str(input('quer continuar?: [S/N] '))
    if perg in 'Nn':
        break
        
#mostar alunos e suas medias
print('  NOME        Média')
for i in range(len(cadastro)):
    for j in range(1):
        print(f'{i}: {cadastro[i][j]:.<12}{cadastro[i][3]}')

while True:
    perg = int(input('digite o numero do aluno: (999 = sair) '))
    if perg >=0 and perg <= len(cadastro):
        print(f'as notas do aluno {cadastro[perg][0]}: {cadastro[perg][1]} , {cadastro[perg][2]}')
    elif perg == 999:
        print('BOLETIM FINALIZADO')
        break
        


           

    
