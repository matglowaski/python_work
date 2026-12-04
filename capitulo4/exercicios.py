#contando até 20
for number in range(1,21):
    print(number)
#Um milhão
for number in range(1,1000001):
    print(number)
#Somando um milhão
milhao = list(range(1,1_000_001))
print(min(milhao))
print(max(milhao))
print(sum(milhao))
#Números ímpares
for n in range(1,21,2):
    print(n)
#Três
tres = list(range(3,31,3))
for n in tres:
    print(n)
#Cubos
cubos = [valor**3 for valor in range(1,11)]  #ambos exercicios de cubo ja estão em list comprehension porem o ultimo foi o néctar
print(cubos)
#Cube Comprehension
print([value**3 for value in range(1,11)])






