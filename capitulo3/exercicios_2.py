places = ['Denver', 'Melbourne', 'Benjn', 'San Francisco', 'Moscow',]
print(sorted(places))
print(places)

places.reverse()
print(places)
places.reverse()
print(places)
places.sort()
print(places)
places.sort(reverse=True)
print(places)

nomes = ['Ronaldinho jogador', 'Ronaldinho anão', 'Ronaldinho sósia',]
print(len(nomes))

cities = ['Curitiba', 'Paranaguá', 'Morretes', 'Céu Azul', 'Foz do Iguaçu', 'Lapa', 'Paranavai', 'Londrina', 'Guaratuba', 'Bombinhas']
cities.sort()
print(cities)
cities.reverse()
print(cities)
cities.remove('Londrina')
print(cities)
cities.append('Cascavel')
cities.sort()
print(cities)
del cities[3]
print(cities)