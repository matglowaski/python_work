respostas = {}
active = True

while active:
    nome = input("Qual seu nome? ")
    resposta = input('Qual carro gostaria de dirigir um dia? ')

    respostas[nome] = resposta

    repetir = input('Mais alguem gostaria de participar?')
    if repetir == 'no':
        active = False

for nome, resposta in respostas.items():
    print(f'{nome} would like to drive a {resposta}')