#Lanchonete
sandwich_orders = ['hambúrguer',
    'pastrami',
    'misto-quente',
    'pastrami',
    'natural de frango',
    'queijo quente',
    'pastrami',
    'cachorro-quente'
    ]

finished_sandwiches = []

while sandwich_orders:
    if 'pastrami' in sandwich_orders: # Ou poderia ter usado um while 'pastrami' in sandwich_orders: aí remove todos
        sandwich_orders.remove('pastrami') 
        continue
    feito = sandwich_orders.pop()
    print(f'{feito} tá pronto')
    finished_sandwiches.append(feito)

print(finished_sandwiches)
