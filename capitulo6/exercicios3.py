#Pessoas
""" pessoa_0 = {'first_name': 'vitor', 
          'last_name' : 'genz',
          'age': 37,
          'city': 'gramado'}
pessoa_1 = {'first_name': 'guilherme', 
          'last_name' : 'coelho',
          'age': 29,
          'city': 'Ribeirão Preto'}
pessoa_2 = {'first_name': 'max', 
          'last_name' : 'verstappen',
          'age': 27,
          'city': 'mônaco'}
pessoas = [pessoa_0, pessoa_1, pessoa_2]
for p in pessoas:
    print(f"\n{p['first_name'].title()} {p['last_name'].title()} mora em {p['city']} aos seus {p['age']} anos de idade") """

#Animais
""" pets_0 = {'cachorro': 'Carlos'}
pets_1 = {'gato': 'Mariana'}
pets_2 = {'papagaio': 'João'}
pets_3 = {'hamster': 'Ana'}
pets_4 = {'coelho': 'Pedro'}

pets = [pets_0, pets_1, pets_2, pets_3, pets_4]
for p in pets:
    for k, v in p.items():
        print(f'\n{v} tem um {k} como animal de estimação') """

#Lugares
""" favorite_places = {
    'ronaldo': {
        'san siro',
        'arena corinthians' 
    },
    'genz':{
        'spa francorchamps',
        'guaporé',
        'daytona'
    },
    'nyang':{
        'studio da riot'
    }
}

for keys, values in favorite_places.items():
        if len(values) == 1:
            print(f'O lugar favorito do {keys} é {values}')
        else:
            print(f'Os lugares favoritos do {keys} são {values}') """
#Cidades
cities = {
    'curitiba': {
        'country': 'Brazil',
        'population': 1_830_795,
        'fact': 'É conhecida como cidade modelo em planejamento urbano.'
    },
    'tokyo': {
        'country': 'Japan',
        'population': 14_000_000,
        'fact': 'Possui uma das maiores regiões metropolitanas do mundo.'
    },
    'paris': {
        'country': 'France',
        'population': 2_100_000,
        'fact': 'É conhecida por abrigar a Torre Eiffel.'
    }
}

print(f"Curitiba fica no {cities['curitiba']['country']} com uma população de {cities['curitiba']['population']} de pessoas e um fato sobre a cidade: {cities['curitiba']['fact']}")
print(f"Tóquio fica no {cities['tokyo']['country']} com uma população de {cities['tokyo']['population']} de pessoas e um fato sobre a cidade: {cities['tokyo']['fact']}")
print(f"Paris fica na {cities['paris']['country']} com uma população de {cities['paris']['population']} de pessoas e um fato sobre a cidade: {cities['paris']['fact']}")




