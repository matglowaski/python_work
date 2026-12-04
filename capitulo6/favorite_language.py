favorite_languages = {'ronaldinho': 'python',
                      'ronaldo' : 'java',
                      'dona': 'rust',
                      'rona': 'c'}
language = favorite_languages['ronaldinho'].title()
print(f"Ronaldinho's favorite language is {language}")

lang = favorite_languages.get('messi', 'Messi n declarou nada')
print(lang)