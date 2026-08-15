expressao = []
valor = str(input('digite sua expressão'))

for i in expressao:
    if i == '(':
        expressao.append(')')
    elif i == ')':
        if len(expressao) > 0:
            expressao.pop()
        else:
            expressao.append(')')
            break

if len(expressao) == 0:
    print('sua expreesao está correta')  
else:
    print('está incorreta')




