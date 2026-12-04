#Olá, admin
users = ['ronaldo', 'bruno', 'ronaldinho', 'rona', 'admin', 'jonas']
usuario = []
if usuario:
    for u in users:
        if users:
            if u == 'admin':
                print(f'Olá {u.title()}, seja bem vindo galo')
            else:
                print(f'Olá {u.title()}, seja vem vindo')
else:
    print('É necessario adicionar usuarios')    
#Verificando nomes 
current_users = ['braxton', 'luke', 'brooks', 'zach', 'riley']
new_users = ['hudson', 'parker', 'dylan', 'mack', 'sam', 'zach']
for nu in new_users:
    if nu in current_users:
        print('Vc precisará usar outro nome')
    else:
        print('Tudo certo com o nome')
#Numeros ordinais
ordinais = ['1', '2', '3', '4', '5', '6', '7', '8', '9',]
for o in ordinais:
    if o == '1':
        print('1st')
    elif o == '2':
        print('2nd')
    elif o == '3':
        print('3rd')
    elif o == '4':
        print('4th')
    elif o == '5':
        print('5th')
    elif o == '6':
        print('6th')
    elif o == '7':
        print('7th')
    elif o == '8':
        print('8th')
    else:
         print('9th')