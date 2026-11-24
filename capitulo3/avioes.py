avioes = ['airbus', 'embraer', 'boeing', 'bombardier']
avioes.sort()#altera permanentemente em ordem alfabetica
print(avioes)
avioes.sort(reverse=True)#altera permanentemente em ordem alfabetica reversa
print(avioes)
print(sorted(avioes))#deixa em ordem alfabetica mas somente para esse print
avioes.reverse()#inverte a ordem da lista, [0] vai pra [-1], [1] pra [-2] ...
print(avioes)