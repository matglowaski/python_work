print('Digite a idade para saber o valor do ingresso de cada um')
print('\nDigite "0" para fechar o programa')

active = True
while active:
    idade = int(input('Qual a idade? '))
    if idade >= 1 and  idade <= 3:
        print('O ingresso é gratuito')
    elif idade > 3 and idade <= 12:
        print('O valor do ingresso é R$10')
    elif idade > 12 and idade < 100:
        print('O valor do ingresso é R$15')
    else:
        active = False