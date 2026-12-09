unconfirmed_users = ['ronaldo', 'sherex', 'el gato']
confirmed_users = []

while unconfirmed_users:
    current_user = unconfirmed_users.pop()

    print(f'Verificando usuário: {current_user.title()}')

    confirmed_users.append(current_user)

for confirmed in confirmed_users:
    print({confirmed.title()})