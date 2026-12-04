#Fatias
squares = [value**2 for value in range(0,21)]
print('Os 3 primeiros elementos da lista são')
print(squares[:3])

print('Os 3 elementos no meio da lista são')
print(squares[9:12])

print('Os 3 últimos elementos da lista são')
print(squares[18:])
#Minhas pizzas, suas pizzas
sabores = ['Escorola', 'Quatro Queijos', 'Aliche']
friend_pizzas = sabores[:]
friend_pizzas.append('Calabresa')
print(sabores)
print(friend_pizzas)
#Mais Loops
my_foods = ['parmegiana', 'bolo', 'misto quente']
friend_foods = my_foods[:]

print('Minhas comidas são')

for mf in my_foods:
    print(f'\t{mf}')

print('\n')
print('Comidas do amigo são')

for ff in friend_foods:
    print(f'\t{ff}')


