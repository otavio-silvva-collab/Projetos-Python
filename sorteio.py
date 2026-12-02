import random
n1=(input('Escreva o de Nome de Um Aluno: '))
n2=(input('Escreva o de Nome de Um Aluno: '))
nw=(input('Escreva o de Nome de Um Aluno: '))
n4=(input('Escreva o de Nome de Um Aluno: '))

n5 = (n1,n2,nw,n4) 
choosed = random.choice(n5)
print("O Aluno vencedor é (a) {}".format(choosed))