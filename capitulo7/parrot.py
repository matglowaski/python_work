prompt = "\nFale algo e vou repetir:"
prompt += "\nSe quiser sair digite 'sair'. "

ativo = True
while ativo:
    message = input(prompt)
    if message == 'sair':
        ativo = False
    else:
        print(message)