pizza = {'crust': 'thick',
         'toppings': ['mushroom', 'black olives', 'onion'],
         }

user_language = {'ronaldo': ['rust', 'python'],
                 'galo': ['assembly'],
                 'nyang': ['python', 'js', 'go'],
                 'raiam': ['c++']}
for name, languages in user_language.items():
    if len(languages) == 1:
        print(f'\nA linguagem favorita do {name.title()} é')
    else: 
        print(f'\nAs linguagens favoritas do {name.title()} são')
    for language in languages:
        print(f'\t{language.title()}')
