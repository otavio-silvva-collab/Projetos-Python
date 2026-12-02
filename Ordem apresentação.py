import random

# 1. Usar colchetes [] para criar uma lista, não uma tupla
e1 = str(input('Digite o nome de um aluno: '))
e2 = str(input('Digite o nome de um aluno: '))
ee = str(input('Digite o nome de um aluno: '))
e4 = str(input('Digite o nome de um aluno: '))


lista_alunos = [e1, e2, ee, e4]

random.shuffle(lista_alunos)
i= random.choice(lista_alunos)
print('A ordem de apresentação é: ')
print(lista_alunos)
