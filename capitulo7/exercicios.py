#Aluguel de carro
prompt = "Qual carro vc gostaria de alugar? "
carro = input(prompt)
print(f'{carro}! É uma ótima escolha')

#Reservas em restaurante
prompt = 'Mesa para quantas pessoas? '
lugares = int(input(prompt))
if lugares > 8:
    print(f'N temos mesa com {lugares} cadeiras no momento, será necessário aguardar')
else:
    print(f'Temos mesa disponível para {lugares} pessoas')
#Múltiplos de dez
prompt = 'Diga um número: '
n = int(input(prompt))
if n % 10 == 0:
    print('Múltiplo de 10')
else:
    print('N é multiplo de dez')