requested_toppings = ['mushrooms', 'green peppers', 'extra cheese']
for rt in requested_toppings:
    print(f'Adicionando {rt}')
print('\nTerminou de fazer sua pizza')

ingredientes = []
if ingredientes:
    for i in ingredientes:
        print(f'Adicionando {i}')
else:
    print('Só a massa?')

available_toppings = ['cogumelo', 'cebola', 'pepperoni',
                     'azeitona', 'catupiry', 'frango']
pedido = ['cogumelo', 'batata', 'frango']
for p in pedido:
    if p in available_toppings:
        print(f'Adicionando {p}')
    else:
        print(f'N temos {p}')
