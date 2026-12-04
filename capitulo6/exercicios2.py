#Glossário
glossario = {'sorted': 'deixa listas em ordem alfabética',
             'title': 'transforma a primeira letra em maiuscula',
             'upper':'deixa todo o texto em maiuscula',
             'lower':'deixa todo o texto em minuscula',
             'sort(reverse=True)': 'deixa em ordem alfabetica invertida'}
for k, v in glossario.items( ):
    print(f' A função {k} {v}')

#Rios
rios = {'danubio': 'alemananha',
        'belém': 'brasil',
        'reno': 'suiça'}
for river, country in rios.items():
    print(f'The {river.title()} River is in {country.title()}')

#Pesquisa
favorite_languages = {'ronaldinho': 'python',
                      'ronaldo' : 'java',
                      'dona': 'rust',
                      'rona': 'c',
                      'ronaldinho anão': 'micropython'}
should_participate = {'ronaldinho', 'dona', 'nyang', 'galo', 'shaw'}

for name in should_participate:
    if name in favorite_languages.keys():
        print(f'Obrigado {name.title()} por responder a pesquisa')
    else:
        print(f'{name.title()} poderia responder a pesquisa?')
