idade = 20
titulo = True
if idade >= 18 and idade <= 70:
    if titulo == False:
        print('Já passou do prazo de tirar o titulo')
    else:
        print('Pode votar')
elif idade >= 16:
    if titulo == False:
        print('Tirar o titulo é opcional, tudo bem')
    else:
        print('Pode votar')
    
    
    