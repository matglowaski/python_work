prompt = "\nFale a cidade que visitou:"
prompt += "\nSe quiser sair digite 'sair'. "

while True:
    city = input(prompt)

    if city == 'sair':
        break
    else:
        print(f'Eu gostaria muito de ir para {city.title()}')