language = ['python', 'c++', 'kotlin', 'assembly']
for l in language:
    if l == 'python':
        print(f'{l.title()}, conhecido pela simplicidade e versatilidade')
    elif l == 'kotlin':
        print(f'{l.title()}, sintaxe concisa')
    else:
        print(f'{l.title()}, sério isso galo?')
players = ['Cristiano Ronaldo', 'Messi', 'Neymar', 'Robben', 'Cassillas']
if 'Messi' and 'Neuer' in players:
    print('Messi e Neuer presentes')
else:
    print('Alguem n está presente')
