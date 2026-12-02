pi=float(input('Digite o valor do seu salário: R$ '))

Aumento= pi * 15  /100
pf= pi + Aumento


print("O Seu Salário base é R${:.2f} portanto com um aumento de 15%  Você ira ganhar a mais R${:.2f} , No total seu novo salário será R${:.2f}".format(pi,Aumento,pf)) 