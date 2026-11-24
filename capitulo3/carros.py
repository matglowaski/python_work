carros = ['Vantage GT3', '911R GT3', '720s GT3', 'R8 GT3', 'NSX GT3']
carros[0] = 'Mustang GT3'
carros.append('Corvette GT3') #append sempre vai pro final
carros.insert(-2, 'Huracan GT3') #insert tu define onde vai ficar
del carros[3] #excluiu o R8 permanentemente, caso tire o valor da lista mas queira usar em outro momento fazer com .pop()
poped_cars = carros.pop()#tira o ultimo elemento. Caso queira especificar só fazer pop(n)
print(carros)
print(poped_cars)
carros.remove('720s GT3') #'remove' retira um elemento da lista pelo seu nome
print(carros)
muito_caro = '911R GT3'
carros.remove(muito_caro)
print(f'A {muito_caro} é muito caro pra mim')

