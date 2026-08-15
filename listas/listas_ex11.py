from time import sleep
from random import randint
print('*='*30)
print(' '*25,'MEGA SENA',' '*15)
print('*='*30)
qunt = int(input('quantos palpites voce quer: '))
for i in range(qunt):
    numeros = [[randint(1,60)],[randint(1,60)],[randint(1,60)],[randint(1,60)],[randint(1,60)],[randint(1,60)]]
    print(f'jogo {i+1}: {numeros}')
    sleep(1)