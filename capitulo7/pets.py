animals = [
    'cachorro',
    'gato',
    'papagaio',
    'cachorro',
    'leão',
    'gato',
    'elefante',
    'cachorro',
    'girafa',
    'gato'
]
print(animals)

while 'cachorro' in animals:
    animals.remove('cachorro')
    
print(animals)