g=str(input("Digite uma frase: ")).upper()

print('A Letra apareceu {} vezes'.format(g.count('A')))
print("A letra  apareceu na posição {}".format(g.find("A")+1))
print("A letra apareceu na utilma posição {}".format(g.rfind("A")+1))